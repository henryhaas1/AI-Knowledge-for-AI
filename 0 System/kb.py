#!/usr/bin/env python3
"""Tools for the AI Research folder. Standard library only; nothing here uses AI.

Run from anywhere:  python3 "<folder>/0 System/kb.py" COMMAND

Looking things up
  search WORDS [--n 12]      findings that match, each with its age and whether it still holds ; --since DATE: only findings published since then
  show "FILE" ID [ID ...]    findings in full (FILE may be part of the name)
  about TAG                  every finding that depends on a model or topic
  who NAME                   every finding from a person or organization
  due [--n 40]               findings that need another look, most urgent first
Reading the web
  fetch URL [--fresh]        read a page as text; records that it was seen and what it said
  verify PATH                check that each finding's page loads and holds its "Find on page" words
  skip URL "reason"          mark a page as read and not worth a finding
Keeping it current
  update [--cap 40]          find what is new or changed since last time and write the worklist
  next [N] [--new] [--over]  the next open items on the worklist; --new: just the newly published; --over: what didn't fit
  done ITEM | drop ITEM "reason"
  event DATE "what happened" --about TAG,TAG     flags every finding that depends on those tags
Housekeeping
  check                      problems in the findings, summaries and cross-references
  index                      rebuild Index.md
  feeds [--baseline]         add newly published pages to the list (update does this itself)
  pages [HOST or words] [--unread]               known pages, and which have not been read
  stats | backup
"""
import sys, os, re, math, json, time, html, glob, hashlib, fcntl, sqlite3, subprocess, tempfile, zipfile, shutil
import datetime as dt, urllib.parse
from html.parser import HTMLParser
from concurrent.futures import ThreadPoolExecutor

SYS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SYS)
P = lambda n: os.path.join(SYS, n)
PAGES, PRINTS, EVENTS, WORK, CONFIG = P('pages.jsonl'), P('fingerprints.jsonl'), P('events.jsonl'), P('worklist.json'), P('config.json'); SETTLED = P('settled.jsonl')
CACHE = os.path.join(tempfile.gettempdir(), 'ai-research-page-cache')
TODAY = dt.date.today()
UA = 'Mozilla/5.0 (compatible; personal-research-reader)'
STATUSES = ('current', 'partly', 'replaced', 'disputed', 'history', 'unreviewed')
FROMS = ('anthropic', 'anthropic-person', 'expert', 'outside')
CONF = json.load(open(CONFIG)) if os.path.exists(CONFIG) else {}

# ---------- small helpers
def die(m): print(m); sys.exit(1)
def day(s):
    try: return dt.date.fromisoformat(str(s)[:10])
    except Exception: return None
def norm(s): return re.sub(r'[^a-z0-9$%]+', '', html.unescape(s).lower())
def host(u): return re.sub(r'^https?://(www\.)?([^/]+).*', r'\2', u)
def canon(u):
    u = re.sub(r'^http://', 'https://', u.strip().replace('&amp;', '&').split('#')[0])
    u, _, q = u.partition('?')
    q = '&'.join(x for x in q.split('&') if x and not re.match(r'(utm_[a-z]+|ref|source|s|gi)=', x))
    return (u + ('?' + q if q else '')).rstrip('/.,;:')
def flat(s):
    """For finding a quote on a page: no spaces or punctuation, but 2.5 is not 25 and two numbers side by side stay apart."""
    s = re.sub(r'(?<=\d),(?=\d{3}\b)', '', html.unescape(s).lower())
    s = re.sub(r'(?<=\d)[^\w$%\0]+(?=\d)', '\1', re.sub(r'(?<=\d)\.(?=\d)', '\0', s))
    return re.sub('[^a-z0-9$%\0\1\u0400-\u04ff\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]+', '', s)
def holds(page, words):
    """page is already flat. "$5" is not in "$50", and "5 hours" is not in "15 hours"."""
    w = flat(words); return re.search((r'(?<![\d\0])' if w[:1].isdigit() else '') + re.escape(w) + (r'(?!\0?\d)' if w[-1:].isdigit() else ''), page)
def tag(t):
    """claude-opus-5-6, Claude-Opus-5.6 and opus-5.6 are one model."""
    t = re.sub(r'(?<=\d)-(?=\d{1,2}\b)', '.', t.strip().lower())
    t = re.sub(r'^((?:claude-)?(?:opus|sonnet|haiku|fable|mythos|gpt|gemini))(?=\d)', r'\1-', t)
    t = re.sub(r'^claude-(\d[\d.]*)-(opus|sonnet|haiku)$', r'\2-\1', t)
    return re.sub(r'^claude-(?=(opus|sonnet|haiku|fable|mythos)-)', '', t)
class Lock:
    def __enter__(s): s.f = open(P('.lock'), 'w'); fcntl.flock(s.f, fcntl.LOCK_EX); return s
    def __exit__(s, *a): s.f.close()
def append(path, *recs):
    with Lock(), open(path, 'ab+') as f:
        if f.tell(): f.seek(-1, 2); f.read(1) == b'\n' or f.write(b'\n')   # an earlier writer was cut off
        f.write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in recs).encode())
def atomic(path, text):
    fd, t = tempfile.mkstemp(dir=os.path.dirname(path)); os.write(fd, text.encode()); os.close(fd); os.chmod(t, 0o644); os.replace(t, path)
def lines(path):
    if not os.path.exists(path): return []
    out = []
    for n, l in enumerate(open(path), 1):
        try: out.append(json.loads(l))
        except ValueError: l.strip() and print('! line %d of %s is damaged and was skipped' % (n, os.path.basename(path)), file=sys.stderr)
    return out
def merged(path):
    """Append-only file: later lines add to or replace earlier ones for the same url."""
    d = {}
    for r in lines(path):
        o = d.setdefault(r['url'], {}); aka = {*o.get('aka', []), *r.get('aka', [])}; first = min(x['first_seen'] for x in (o, r) if x.get('first_seen')) if o.get('first_seen') or r.get('first_seen') else None
        o.update(r)
        if aka: o['aka'] = sorted(aka)
        if first: o['first_seen'] = first
    return d
def compact(path):
    with Lock():
        d = merged(path)
        atomic(path, ''.join(json.dumps(d[k], ensure_ascii=False) + '\n' for k in sorted(d)))
def alias_map(pages): return {a: u for u, r in pages.items() for a in r.get('aka', [])}

# ---------- reading a page
VOID = {'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr'}
SKIP = {'script','style','noscript','svg','template','nav','footer','aside','form','iframe','select'}
BLOCK = {'p','li','h1','h2','h3','h4','h5','h6','tr','pre','blockquote','div','section','article','main','dt','dd','figcaption','br','table','ul','ol'}
class Text(HTMLParser):
    def __init__(s, skip): super().__init__(convert_charrefs=True); s.o = []; s.stack = 0; s.skip = skip
    def handle_starttag(s, t, a):
        if t in s.skip: s.stack += 1
        elif t in ('td', 'th'): s.o.append(' | ')
        elif t == 'sup': s.o.append('^')   # so a footnote mark is not read as part of a number
        elif re.fullmatch('h[1-6]', t): s.o.append('\n' + '#' * int(t[1]) + ' ')
        elif t in BLOCK: s.o.append('\n')
    def handle_endtag(s, t):
        if t in s.skip and s.stack: s.stack -= 1
        elif t in BLOCK: s.o.append('\n')
    def handle_data(s, d):
        if not s.stack: s.o.append(d)
def totext(h, skip):
    x = Text(skip); x.feed(h.replace('<![', '<! ['))   # odd <![...]> marks crash the parser
    return '\n'.join(l for l in (re.sub(r'\s+', ' ', l).strip(' |') for l in ''.join(x.o).split('\n')) if l and not re.fullmatch('#+', l))
def pubdate(raw, url):
    slug = url.rstrip('/').split('/')[-1]
    m = re.search(r'arxiv\.org/(?:abs|pdf|html)/', url) and re.search(r'citation_date" content="([\d/]+)"', raw)
    if m: return m[1].replace('/', '-')
    pats = [r'"datePublished"\s*:\s*"(\d{4}-\d\d-\d\d)', r'article:published_time"[^>]*content="(\d{4}-\d\d-\d\d)',
            r'content="(\d{4}-\d\d-\d\d)[^"]*"[^>]*article:published_time']
    if 'anthropic.com' in url:
        # the page's own record sits next to its slug; related posts have records of their own
        hits = [(abs(a.start() - b.start()), a[1]) for a in re.finditer(r'publishedOn\\?":\\?"(\d{4}-\d\d-\d\d)', raw)
                for b in re.finditer(r'current\\?":\\?"' + re.escape(slug) + r'\\?"', raw)]
        if hits: return min(hits)[1]
        pats.append(r'publishedOn\\?":\\?"(\d{4}-\d\d-\d\d)')
    pats += [r'<time[^>]*datetime="(\d{4}-\d\d-\d\d)', r'"(?:date|published|publishDate|published_at)\\?"\s*:\s*\\?"(\d{4}-\d\d-\d\d)']
    for p in pats:
        m = re.search(p, raw)
        if m: return m[1]
    return 'unknown'
def fetch(url, fresh=False, record=True, since=None, rebase=False):
    """-> dict(url, ok, code, title, published, text, full). A failed read is 'unknown', never 'gone'.
    Uses a copy read after `since` (default: the last day). What the page said is remembered at the first reading and then
    only with rebase, when a worklist item is closed; otherwise reading a changed page would hide the change from "update"."""
    os.makedirs(CACHE, exist_ok=True)
    url = canon(url); cf = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + '.json')
    r = json.load(open(cf)) if os.path.exists(cf) and not fresh else None; read = os.path.getmtime(cf) if r else 0
    if r and read < (since or time.time() - 86400): r = None
    if r and not r['ok'] and (r['code'][:1] != '4' or r['code'] == '429'): r = None   # an outage passes
    if not r:
        tmp = tempfile.mktemp(dir=CACHE)
        for u in (url, url.replace('https://', 'http://', 1)):
            c = subprocess.run(['curl', '-sL', '--compressed', '--connect-timeout', '10', '-m', '45', '--max-filesize', '40000000', '-A', UA, '-o', tmp,
                                '-w', '%{http_code}\t%{content_type}\t%{url_effective}', u], capture_output=True, text=True, errors='replace')
            if c.returncode not in (7, 35, 60): break   # refused or bad certificate: a few old sites only have http
        code, ctype, final = (c.stdout.split('\t') + ['', ''])[:3]
        raw = open(tmp, 'rb').read() if os.path.exists(tmp) else b''
        title = ''; pub = 'unknown'
        if raw[:5] == b'%PDF-':
            text = subprocess.run(['pdftotext', '-layout', tmp, '-'], capture_output=True).stdout.decode('utf8', 'replace')
            text = re.sub(r'[ \t]+', ' ', text); full = text; title = next((l.strip() for l in text.split('\n') if len(l.strip()) > 8), '')[:120]
        else:
            s = raw.decode('utf8', 'replace')
            if re.search(r'<(html|body|!doctype html)', s[:4000], re.I):
                m = re.search(r'property="og:title"[^>]*content="([^"]*)"', s) or re.search(r'<title[^>]*>(.*?)</title>', s, re.S)
                title = html.unescape(m[1]).strip()[:160] if m else ''; pub = pubdate(s, final or url)
                full = totext(s, {'script', 'style', 'noscript', 'svg', 'template'})
                m = re.search(r'<main\b.*</main>', s, re.S | re.I) or re.search(r'<article\b.*</article>', s, re.S | re.I)
                skip = SKIP - {'aside'} if re.search(r'(^|\.)(claude\.com|anthropic\.com)$', host(final or url)) else SKIP   # their note and warning boxes are asides
                text = totext(m[0] if m else s, skip)
                if len(text) < 600: text = totext(s, skip)
                if len(text) < 600: text = full
            else:
                text = full = s; m = re.search(r'^# (.+)', s, re.M); title = m[1][:160] if m else ''
        if os.path.exists(tmp): os.remove(tmp)
        ok = code.startswith('2') and len(text) > 200
        if ok and re.search(r'just a moment|captcha|access denied|are you a robot|enable javascript', (title + text[:300]).lower()) and len(text) < 2500: ok = False
        r = dict(url=canon(final or url), asked=url, ok=ok, code=code, title=re.sub(r'\s+', ' ', title), published=pub, text=text, full=full)
        if ok or not os.path.exists(cf) or time.time() - os.path.getmtime(cf) > 86400 or not json.load(open(cf))['ok']:   # keep today's good copy through an outage
            t2 = cf + str(os.getpid()); json.dump(r, open(t2, 'w')); os.replace(t2, cf)
    if record and r['ok']:
        old = merged(PAGES).get(r['url'], {})
        rec = dict(url=r['url'], title=r['title'], seen=str(TODAY), first_seen=old.get('first_seen', str(TODAY)), opened=str(TODAY))
        if r['published'] != 'unknown': rec['published'] = r['published']
        if url != r['url']: rec['aka'] = sorted(set(old.get('aka', []) + [url]))
        if any(old.get(k) != v for k, v in rec.items()): append(PAGES, rec)
        if rebase or not old.get('opened'): append(PRINTS, dict(url=r['url'], on=str(TODAY), s=prints(r['text'])))
    return r
def sentences(t):
    for l in t.split('\n'):
        for s in re.split(r'(?<=[.!?])\s+', re.sub(r'^\W*\d{1,3}\W+', '', l)):
            n = norm(s)
            if len(n) >= 25 or (len(n) >= 4 and re.search(r'\d', n)): yield s, hashlib.sha1(n.encode()).hexdigest()[:8]
def prints(t): return ''.join(sorted({h for _, h in sentences(t)}))
def losskey(f, x): return hashlib.sha1(('%s|%s|%s' % (f.file, f.id, flat(x))).encode()).hexdigest()[:16]
def settled():
    """words already known to be off their page and judged, so an update doesn't bring them up again"""
    return {json.loads(l)['k'] for l in open(SETTLED) if l.strip().endswith('}')} if os.path.exists(SETTLED) else set()
def newsentences(t, stored):
    old = {stored[i:i+8] for i in range(0, len(stored), 8)}; seen = set(); out = []
    for s, h in sentences(t):
        if h not in old and h not in seen: seen.add(h); out.append(s)
    return out

# ---------- the findings
class F(dict):
    __getattr__ = dict.get
def topicfiles(): return sorted((f for f in glob.glob(os.path.join(ROOT, '[0-9]*', '*.md')) if not os.path.basename(os.path.dirname(f)).startswith(('0 ', '9 '))),
                                key=lambda f: (int(re.match(r'\d+', os.path.basename(os.path.dirname(f)))[0]), f))
URLRE = re.compile(r'https?://(?:[^\s<>()\]"`]|\([^\s<>()]*\))+')
FIELD = re.compile(r'\|\s*(?=(?:status|by|from|published|checked|shelf|about|see)\s*:)')
def quoted(s):
    """The pieces in quotation marks; marks inside a piece stay part of it."""
    out = []; depth = 0
    for m in re.finditer('[“”"]', s):
        if m[0] == '“' or m[0] == '"' and (m.start() == 0 or s[m.start() - 1] in ' (,;\n'):
            if not depth: a = m.end()
            depth += 1
        elif depth:
            depth -= 1
            if not depth: out.append(s[a:m.start()])
    return out if out and not depth else re.findall(r'[“"]([^”"]+)[”"]', s)
def parse(path):
    t = open(path).read(); name = os.path.basename(path)[:-3]; out = []; urls = {}
    bare = re.sub(r'^```.*?^```', lambda m: re.sub(r'[^\n]', ' ', m[0]), t, flags=re.M | re.S)   # a # inside code is not a heading
    heads = list(re.finditer(r'^(#{3,4}) (.+)$', bare, re.M))
    allh = [m.start() for m in re.finditer(r'^#{1,4} ', bare, re.M)] + [len(t)]
    for m in heads:
        body = t[m.end():min(x for x in allh if x > m.start())]
        if not re.search(r'^[-*] \*\*(Sources?|Track|What it says):?\*\*', body, re.M): continue   # missing parts are reported by "check"
        i = re.match(r'([A-Z]{0,2}\d+[a-z]?)\.?\s+(.*)', m[2])
        f = F(file=name, path=path, id=i[1] if i else None, title=(i[2] if i else m[2]), body=body.strip(), pos=m.start(), line=t.count('\n', 0, m.start()) + 1)
        for label, key in (('Track', 'track'), ('What it says', 'says'), ('Sources?', 'source'), ('Kind', 'kind'), (r'Current\?', 'why'), ('Find on page', 'find')):
            x = re.search(r'^[-*] \*\*' + label + r':?\*\*:?[ \t]*(.*?)(?=\n+[-*] \*\*|' + ('' if key in ('says', 'why') else r'\n\n|') + r'\Z)', body, re.M | re.S)
            if x: f[key] = x[1].strip()
        for part in FIELD.split(f.track or ''):
            if ':' in part: k, v = part.split(':', 1); f['t_' + k.strip()] = v.strip(' |\n')
        f['urls'] = [canon(u) for u in URLRE.findall(f.source or '')]
        if 'arxiv' in (f.source or '').lower(): f['urls'] += [u for u in ('https://arxiv.org/abs/' + x for x in re.findall(r'(?<![\d/.])(\d{4}\.\d{5})', f.source)) if not any(u[-10:] in x for x in f.urls)]
        if not f.urls:
            for ref in re.findall(r'\b([A-Z]{1,2}\d+)\b', f.source or ''): f['urls'] = urls.get(ref, []) or f.urls
            if not f.urls and re.search(r'same page|above|as in|same post', (f.source or '').lower()) and out: f['urls'] = out[-1].urls
        if f.id: urls[f.id] = f.urls
        f['about'] = [tag(a) for a in (f.t_about or '').split(',') if a.strip()]
        f['checked'] = day(f.t_checked)
        q = f.find and quoted(f.find) or ([f.find] if f.find else [])
        if not q:
            for l in (f.says or '').replace('“', '"').replace('”', '"').split('\n'):
                if l.count('"') % 2 == 0: q += [x for x in l.split('"')[1::2] if len(x.split()) >= 4]
        f['anchors'] = [p for x in q for p in re.split(r'\.\.\.|…|\[[^\]]*\]', x) if len(flat(p)) > (3 if re.search(r'\d', p) else 6)]
        out.append(f)
    return out
def findings(): return [f for p in topicfiles() for f in parse(p)]
def shelf(f):
    s = f.t_shelf or ''
    return None if s in ('never', '') else int(re.sub(r'\D', '', s) or 120)
EV = None
def events():
    global EV
    if EV is None: EV = [dict(e, about=[tag(t) for t in e['about']]) for e in lines(EVENTS)]
    return EV
def state(f):
    """-> (urgency, label). 0 means nothing wrong. Age is shown, never 'fresh'."""
    st = f.t_status
    if not f.track: return 2, 'NOT REVIEWED YET'
    if st == 'replaced': return 0, 'REPLACED' + (', see ' + f.t_see if f.t_see else '')
    if st == 'history': return 0, 'HISTORY (true then; not advice for now)'
    c = f.checked; age = (TODAY - c).days if c else None
    hit = [e for e in events() if set(e['about']) & set(f.about) and (not c or c < day(e['date']))]
    base = {'partly': 'HOLDS ONLY IN PART' + (', see ' + f.t_see if f.t_see else ''), 'disputed': 'DISPUTED' + (', see ' + f.t_see if f.t_see else ''), 'unreviewed': 'NOT REVIEWED YET', 'current': ''}.get(st, 'STATUS NOT CLEAR ("%s")' % (st or ''))
    when = 'checked %s' % ('today' if age == 0 else '%d days ago' % age) if age is not None else 'never checked'
    lab = ' · '.join(x for x in (base, when) if x)
    if hit: return 4, lab + ' · LOOK AGAIN: ' + hit[-1]['what'] + ' (' + hit[-1]['date'] + ')'
    if not c: return 2, lab + ' · LOOK AGAIN: no date it was checked'
    s = shelf(f)
    if s and age is not None and age > s: return (3 if s <= 45 else 1), lab + ' · LOOK AGAIN: past its %d days' % s
    if s and s <= 45: lab += ' · changes often, look at the live page before relying on it'
    return (2 if st not in ('current', 'partly', 'disputed') else 0), lab
def head(f):
    who = f.t_by or (f.kind or '')[:60]
    return '[%s %s] %s\n    %s (%s) · said %s · %s' % (f.file, f.id or '(no number)', f.title, who, f.t_from or '?', f.t_published or 'unknown', state(f)[1])

# ---------- commands: looking up
STOP = set('''the an of is are was were be been am to in for and or but so if than then that this these those there it its what which who whom whose why how when
 where do does did done doing can could should would will shall may might must have has had having on with at by from as into about between without up out off not no
 my me you your we our us they them their he she his her someone something somebody anyone anything everything thing things one ones just only really very much many more most some
 any all also too still even get gets getting got make makes making go goes going want need use uses using used say says tell know think best better good way ways
 isn aren don doesn didn won can ll ve re now new newest today currently big work works working last weeks week far use using thing things really actually set tell know most much many good better without wasting way ways'''.split())
def bullets(p):
    """the points of a file's In short, for search"""
    m = re.search(r'^## In short\b.*?\n(.*?)(?=^## |\Z)', open(p).read(), re.M | re.S)
    return [re.sub(r'\s+', ' ', b).strip() for b in re.split(r'\n(?=\s*(?:[-*]|\d+\.) )|\n\s*\n', m[1]) if len(b.split()) > 6] if m else []
def c_search(a):
    n = int(opt(a, '--n', 12)); since = opt(a, '--since', ''); q = ' '.join(a); fs = findings()
    if since and not day(since): die('--since needs a date like 2026-12-01')
    short = [(os.path.basename(p)[:-3], b) for p in topicfiles() for b in bullets(p)]
    db = sqlite3.connect(':memory:'); db.execute("create virtual table t using fts5(title, says, rest, file, tokenize='porter unicode61')")
    db.executemany('insert into t(rowid,title,says,rest,file) values(?,?,?,?,?)', [(i, f.title, f.says or f.body, f.body.replace(f.says or '\0', ''), f.file) for i, f in enumerate(fs)])
    db.execute("create virtual table b using fts5(says, file, tokenize='porter unicode61')"); db.executemany('insert into b(rowid,says,file) values(?,?,?)', [(i, b, f) for i, (f, b) in enumerate(short)])
    words = re.findall(r'[\w.\-]+', q.lower()); syn = {w: g for g in CONF.get('same_words', []) for w in g}; syn = {**{w + 's': g for w, g in syn.items()}, **syn}
    groups = list(dict.fromkeys('(' + ' OR '.join('"%s"' % x for x in sorted({w, *syn.get(w, []), *(y for v in w.split('-')[:3] if len(v) > 4 and '-' in w for y in [v] + syn.get(v, []))})) + ')' for w in [w for w in words if w in syn or w not in STOP and len(w) > 1] or words))
    def ranked_rows(table, weights, cover):   # best match first; for summaries, one that covers more of the question's words comes first (for findings that made results worse when tested)
        if not groups: return []
        sc = dict(db.execute('select rowid, -bm25(%s,%s) from %s where %s match ?' % (table, weights, table, table), (' OR '.join(groups),))); cov = {}; whole = 0; total = db.execute('select count(*) from ' + table).fetchone()[0] or 1
        for g in groups:
            hit = [i for (i,) in db.execute('select rowid from %s where %s match ?' % (table, table), (g,))]; w = math.log(1 + total / (1 + len(hit))) ** 1.5; whole += w   # a rare word says more than a common one
            for i in hit: cov[i] = cov.get(i, 0) + w
        return sorted(sc, key=lambda i: -sc[i] * (cov.get(i, 0) / whole if cover else 1))
    rows = [i for i in ranked_rows('t', '3,1,0.3,2', False) if not since or (day(fs[i].t_published) or dt.date(2000, 1, 1)) >= day(since)][:max(n * 2, 24)]
    rows = sorted(rows, key=lambda i: rows.index(i) + 6 * (fs[i].t_status in ('replaced', 'history')))[:n]   # lower, not hidden
    tops = []
    for i in ([] if since else ranked_rows('b', '1,0.7', True)[:12]):
        if len(tops) < 3 and sum(short[i][0] == short[j][0] for j in tops) < 2: tops.append(i)
    if not rows:
        print('Nothing here matches. Look in Index.md for the nearest file; if it is not covered, search the web, say so in the answer, and add the question to "Coverage and gaps.md".'); return
    if tops:
        print('From the summaries (for a broad question, read that file\'s "In short" and "Where sources disagree"):')
        for i in tops: print('  [%s] %s' % (short[i][0], short[i][1][:330]))
        print()
    for i in rows: print(head(fs[i])); print('    ' + re.sub(r'\s+', ' ', fs[i].says or '')[:230]); print()
    print('In full: kb.py show "FILE" ID')
def pick(name):
    ps = [p for p in topicfiles() if name.lower().replace('.md', '') == os.path.basename(p)[:-3].lower()] or [p for p in topicfiles() if name.lower().replace('.md', '') in os.path.basename(p).lower()]
    if len(ps) != 1: die('File name matches %d files: %s' % (len(ps), [os.path.basename(p) for p in ps[:8]]))
    return ps[0]
def c_show(a):
    p = pick(a[0]); print(os.path.relpath(p, ROOT) + '\n'); want = [x.strip(',.').upper() for x in a[1:]]; fs = parse(p); have = {(f.id or '').upper() for f in fs}
    for x in want:
        if x not in have: print('No %s in this file. It has: %s\n' % (x, ', '.join(f.id for f in fs if f.id)))
    for f in fs:
        if (f.id or '').upper() in want: print('#### %s. %s   <%s>\n%s\n' % (f.id, f.title, state(f)[1], f.body))
    names = tuple(os.path.basename(q)[:-3] for q in topicfiles()); d = re.search(r'^## Where sources disagree\b.*?(?=^## |\Z)', open(p).read(), re.M | re.S)
    for para in (re.split(r'\n\s*\n|\n(?=- )', d[0])[1:] if d else []):
        if set(ids(para, names)) & set(want): print('Where sources disagree: ' + para.strip() + '\n')
def c_about(a):
    hits = [f for f in findings() if tag(a[0]) in f.about]
    for f in hits: print(head(f))
    print('%d findings tagged %s.%s' % (len(hits), tag(a[0]), '' if hits else ' The tag list is in config.json; "search" looks at the words instead.'))
def c_who(a):
    q = ' '.join(a).lower(); hits = [f for f in findings() if q in (f.t_by or '').lower()]
    for f in hits: print(head(f))
    print('%d findings by %s.' % (len(hits), q))
def ranked():
    sm = summarized()
    r = [(state(f)[0] * 2 + ((f.file, f.id) in sm), f) for f in findings() if state(f)[0]]
    return sorted(r, key=lambda x: (-x[0], x[1].checked or dt.date(2000, 1, 1)))
def c_due(a):
    n = int(opt(a, '--n', 40)); r = ranked()
    for _, f in r[:n]: print(head(f))
    print('\n%d in all.' % len(r))

# ---------- commands: web
def c_fetch(a):
    fresh = flag(a, '--fresh'); r = fetch(a[0], fresh)
    if not r['ok']: die('COULD NOT READ (%s) %s\nDo not retry or work around it; find the same fact somewhere else.' % (r['code'], a[0]))
    f = os.path.join(CACHE, re.sub(r'\W+', '-', r['url'])[-80:] + '-' + hashlib.sha1(r['url'].encode()).hexdigest()[:6] + '.txt'); open(f, 'w').write(r['text'])
    print('title: %s\nurl: %s\npublished: %s   (from the page code; check it against the page)\nwords: %d\nread it here: %s' % (r['title'], r['url'], r['published'], len(r['text'].split()), f))
def reader(**how):
    """fetch for many pages: one broken page can't stop the run, and a site that fails three times in a row is left alone."""
    down = {}
    def read(u):
        h = host(u)
        if down.get(h, 0) >= 3: return dict(url=u, ok=False, code='site not answering', text='', full='', published='unknown')
        try: r = fetch(u, **how)
        except Exception as e: r = dict(url=u, ok=False, code='error: ' + type(e).__name__, text='', full='', published='unknown')
        down[h] = down.get(h, 0) + 1 if r['code'][:1] in '05' or r['code'] == '429' else 0
        return r
    return read
def c_verify(a):
    p = a[0] if os.path.exists(a[0]) else pick(a[0]); bad = 0; fs = parse(p); print('%d findings in %s' % (len(fs), os.path.basename(p)))
    urls = list(dict.fromkeys(u for f in fs for u in f.urls)); page = {}
    with ThreadPoolExecutor(6) as ex: got = dict(zip(urls, ex.map(reader(), urls)))
    for f in fs:
        ps = fmt(f)
        if not f.urls: ps.append('no web address on the Source line')
        rs = [got[u] for u in f.urls]
        ps += ['page could not be read: %s (%s)' % (u, r['code']) for u, r in zip(f.urls, rs) if not r['ok']]
        for u, r in zip(f.urls, rs):
            if u not in page: page[u] = flat(r['full'])
        lost = [x for x in f.anchors if not any(holds(page[u], x) for u in f.urls)]
        if rs and not f.anchors: ps.append('no "Find on page" words')
        elif lost and rs and any(r['ok'] for r in rs): ps.append('%swords not on the page%s: %s' % ('' if len(lost) == len(f.anchors) else 'some ', '' if all(r['ok'] for r in rs) else 's that could be read', lost[0][:90]))
        if any(r['ok'] for r in rs):
            pp = [r['published'] for r in rs if r['published'] != 'unknown']
            if pp and day(f.t_published) and len(rs) == 1 and abs((day(f.t_published) - day(pp[0])).days) > 3 if pp and day(pp[0]) else False: ps.append('published date is %s here, %s in the page code' % (f.t_published, pp[0]))
        if ps: bad += 1; print('! %s: %s' % (f.id or f.title[:50], '; '.join(ps)))
    print('all good' if not bad else '%d to look at' % bad)
def c_skip(a): append(PAGES, dict(url=canon(a[0]), skipped=a[1] if len(a) > 1 else 'nothing new', opened=str(TODAY))); print('skipped')

# ---------- commands: keeping current
def feed_urls(fd):
    """-> [(url, title, date)] or None when the feed could not be read"""
    c = subprocess.run(['curl', '-sL', '--compressed', '-m', '60', '-A', UA, fd['url']], capture_output=True).stdout.decode('utf8', 'replace')
    out = []
    if re.search(r'<(rss|feed|rdf)', c[:3000], re.I):
        for it in re.findall(r'<(?:item|entry)\b.*?</(?:item|entry)>', c, re.S):
            l = re.search(r'<link[^>]*rel="alternate"[^>]*href="([^"]+)"', it) or re.search(r'<link[^>]*>\s*(?:<!\[CDATA\[)?\s*(http[^<\]]+)', it) or re.search(r'<link[^>]*href="([^"]+)"', it) or re.search(r'<id>\s*(http[^<]+)', it)
            t = re.search(r'<title[^>]*>(.*?)</title>', it, re.S); d = re.search(r'<(?:pubDate|published|updated|dc:date)[^>]*>([^<]+)', it)
            if l: out.append((l[1], html.unescape(re.sub(r'<!\[CDATA\[|\]\]>|<[^>]+>', '', t[1])).strip() if t else '', rssdate(d[1]) if d else ''))
    elif '<urlset' in c[:2000]: out = [(u, '', '') for u in re.findall(r'<loc>\s*([^<\s]+)', c)]
    elif fd.get('kind') == 'links':
        from urllib.parse import urljoin
        for h, t in re.findall(r'<a\b[^>]*href="([^"#]+)"[^>]*>(.*?)</a>', c, re.S):
            out.append((urljoin(fd['url'] + ('' if fd['url'].endswith('/') else '/'), h) if not h.startswith('/') else urljoin(fd['url'], h), re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()[:140], ''))
    else: out = [(u, t, '') for t, u in re.findall(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', c)]
    inc, exc = fd.get('only'), fd.get('not')
    out = [(re.sub(r'(platform\.claude\.com/.*|code\.claude\.com/.*)\.md$', r'\1', canon(u)), t, d) for u, t, d in out]
    return [x for x in dict.fromkeys(out) if (not inc or re.search(inc, x[0])) and (not exc or not re.search(exc, x[0]))] or None   # nothing left means the site or its addresses changed
def rssdate(s):
    if day(s): return s.strip()[:10]
    from email.utils import parsedate_to_datetime
    try: return str(parsedate_to_datetime(s.strip()).date())
    except Exception: return ''
def c_feeds(a, quiet=False):
    base = flag(a, '--baseline')   # everything known today counts as already there, not as news
    pages = merged(PAGES); aka = alias_map(pages); cited = {u for f in findings() for u in f.urls}; new = []; recs = []; failed = []
    feeds = CONF.get('feeds', [])
    with ThreadPoolExecutor(8) as ex: res = list(ex.map(feed_urls, feeds))
    for fd, r in zip(feeds, res):
        if r is None: failed.append(fd['name']); continue
        for u, t, d in r:
            if u in pages or u in aka: continue
            rec = dict(url=u, title=t, first_seen=str(TODAY), feed=fd['name']); pages[u] = rec
            if d: rec['published'] = d
            if fd.get('background') or base: rec['background'] = True if base else 'new'
            recs.append(rec); u in cited or new.append(rec)
    append(PAGES, *recs)
    if not quiet:
        by = {}
        for r in new: by[r['feed']] = by.get(r['feed'], 0) + 1
        for k, v in by.items(): print('%5d new  %s' % (v, k))
    if failed: print('Could not read these feeds: ' + ', '.join(failed))
    return failed
def unread(pages, cited):
    aka = alias_map(pages); used = lambda u: u in cited or pages.get(u, {}).get('skipped')
    return [r for u, r in pages.items() if not used(u) and not used(aka.get(u)) and not (set(r.get('aka', [])) & cited)]
def c_update(a):
    cap = int(opt(a, '--cap', 40)); w = json.load(open(WORK)) if os.path.exists(WORK) else {'items': []}
    left = [i for i in w['items'] if i['state'] == 'open']
    if left and not flag(a, '--new'): die('An update from %s is unfinished: %d items open. Carry on with "next", or start over with "update --new".' % (w['started'], len(left)))
    if flag(a, '--no-backup') is False: c_backup([])
    mark = P('.updating'); again = os.path.exists(mark) and time.time() - os.path.getmtime(mark) < 86400
    if again: print('The last update was stopped part way. Pages it had read are not read again.')
    else: open(mark, 'w').close()
    start = os.path.getmtime(mark)
    print('Reading feeds...'); down = {n: w.get('feeds_down', {}).get(n, str(TODAY)) for n in c_feeds([], quiet=True)}
    fs = findings(); by = {}; new = [r for r in unread(merged(PAGES), {u for f in fs for u in f.urls}) if r.get('feed') and r.get('background') is not True]
    grouped = {x['name'] for x in CONF.get('feeds', []) if x.get('group') or x.get('background')}
    for f in fs:
        if f.t_status in ('replaced', 'history'): continue
        for u in f.urls: by.setdefault(u, []).append(f)
    pr = merged(PRINTS); pages = merged(PAGES); aka = alias_map(pages); read = reader(record=False, since=start); count = [0]
    todo = sorted(by, key=lambda u: pages.get(aka.get(u, u), {}).get('seen') or '')   # longest unseen first, in case a site cuts us off
    print('Re-reading %d cited pages, up to %d minutes. If this is stopped, run the same command again and it carries on.' % (len(by), len(by) // 120 + 1), flush=True)
    def look(u):
        r = read(u); full = flat(r['full']); old = pr.get(r['url']); count[0] += 1
        if count[0] % 200 == 0: print('  %d' % count[0], flush=True)
        return dict(url=r['url'], ok=r['ok'], code=r['code'], has={x for f in by[u] for x in f.anchors if holds(full, x)}, new=newsentences(r['text'], old['s']) if old and r['ok'] else [], base=None if old or not r['ok'] else prints(r['text']))
    with ThreadPoolExecutor(6) as ex: got = dict(zip(todo, ex.map(look, todo)))
    items = []; seen = []; bad = []; lost = {}; gone = {}; known = settled()
    for f in {id(f): f for l in by.values() for f in l}.values():
        f['off'] = [x for x in f.anchors if not any(x in got[u]['has'] for u in f.urls) and losskey(f, x) not in known]
        if f.off and all(got[u]['ok'] for u in f.urls):
            lost.setdefault(next((u for u in f.urls if got[u]['new']), f.urls[0]), []).append(f)
    for u, r in got.items():
        since = pages.get(u, {}).get('unreadable')
        if not r['ok']:
            bad.append((u, r['code'])); since or seen.append(dict(url=u, unreadable=str(TODAY)))
            if since and (TODAY - day(since)).days >= 13: gone.setdefault(host(u), []).append((since, u))
            continue
        seen.append(dict(url=r['url'], seen=str(TODAY)))
        if since: seen.append(dict(url=u, unreadable=None))
        if u in lost: items.append(dict(rank=1 if any(f.find for f in lost[u]) else 4, kind='changed page', url=r['url'], why='words these findings rest on are gone: ' + ', '.join('%s %s ("%s")' % (f.file, f.id, f.off[0][:60]) for f in lost[u][:12]), settles=[losskey(f, x) for f in lost[u] for x in f.off], new=[s[:200] for s in r['new'][:12]]))
        elif len(r['new']) > 2 and re.search(CONF.get('living_pages', '$^'), r['url']): items.append(dict(rank=5, kind='changed page', url=r['url'], why='%d new sentences; cited by %d findings' % (len(r['new']), len(by[u])), new=[s[:200] for s in r['new'][:12]]))
    append(PAGES, *seen); append(PRINTS, *(dict(url=r['url'], on=str(TODAY), s=r['base']) for r in got.values() if r['base']))
    for h, l in gone.items(): items.append(dict(rank=3, kind='unreadable pages', url=h, pages=[u for _, u in l], why='not readable since %s: %d cited pages. Confirm the facts somewhere else.' % (min(l)[0], len(l)), new=[u for _, u in l[:12]]))
    for n, since in down.items():
        if since < str(TODAY): items.append(dict(rank=3, kind='broken feed', url=n, why='not readable since %s, so its news is being missed. Find its new address and fix it in config.json.' % since))
    for g in sorted(grouped):
        ps = sorted((r for r in new if r['feed'] == g), key=lambda r: r.get('published') or r['first_seen'], reverse=True)[:40]
        if ps: items.append(dict(rank=4, kind='new posts', feed=g, urls=[r['url'] for r in ps], why='%s: %d new. Read only what adds something; the rest are set aside when this item is done.' % (g, len(ps)),
                                 new=['%s %s %s' % (r.get('published', ''), r.get('title', ''), r['url']) for r in ps]))
    for r in sorted(new, key=lambda r: r.get('published') or r['first_seen'], reverse=True):   # newest first
        if r['feed'] in grouped: continue
        items.append(dict(rank=2, kind='new page', url=r['url'], why=(r.get('title') or '') + ' ' + (r.get('published') or '') + ' (' + r['feed'] + ')'))
    stale = {}
    for s, f in ranked():
        if s >= 6 or (s >= 2 and s % 2): stale.setdefault((3 if s >= 8 else 4, f.file), []).append(f)
    for (rank, name), l in stale.items():
        for i in range(0, len(l), 10): items.append(dict(rank=rank, kind='look again', file=name, finding=name + ': ' + ', '.join(str(f.id) for f in l[i:i + 10]), why='%d findings' % len(l[i:i + 10]), new=['%s: %s' % (f.id, state(f)[1]) for f in l[i:i + 10]]))
    g = P('Coverage and gaps.md')
    if os.path.exists(g):
        for q in re.findall(r'^- \[ \] (.+)$', open(g).read(), re.M): items.append(dict(rank=3, kind='question', why=q))
    key = lambda i: i['kind'] + str(i.get('url') or i.get('file') or i.get('feed') or i['why'])   # each update an item waits moves it up one place
    waited = {key(i): i.get('waited', 0) + 1 for i in w.get('left_over', [])}
    for i in items: i['waited'] = waited.get(key(i), 0)
    order = lambda i: i['rank'] - i['waited']; items.sort(key=order)
    news = [i for i in items if i['kind'] == 'new page'][:cap // 3]   # a third of the places are kept for what was just published
    rest = [i for i in items if not any(i is x for x in news)]; keep = sorted(news + rest[:cap - len(news)], key=order); over = rest[cap - len(news):]
    for n, i in enumerate(keep, 1): i.update(n=n, state='open')
    atomic(WORK, json.dumps(dict(started=str(TODAY), feeds_down=down, items=keep, left_over=over), indent=1, ensure_ascii=False)); compact(PAGES); compact(PRINTS); os.path.exists(mark) and os.remove(mark)
    cnt = {}
    for i in keep: cnt[i['kind']] = cnt.get(i['kind'], 0) + 1
    print('\nWorklist: %s. Left for next time: %d (kb.py next --over lists them).' % (', '.join('%d %s' % (v, k) for k, v in cnt.items()) or 'empty', len(over)))
    if bad: print('%d pages could not be read this time (not treated as changed): %s' % (len(bad), ', '.join('%s %s' % (c, u) for u, c in bad[:15])))
    print('Now: 1) record big changes with "event"  2) work through "next"')
def worklist():
    if not os.path.exists(WORK): die('No worklist. Run "update".')
    return json.load(open(WORK))
def c_next(a):
    if os.path.exists(P('.updating')): print('An update was stopped before its worklist was written, or is still running. If none is running, run "update" again; it carries on.\n')
    w = worklist()
    if flag(a, '--new'):
        for i in sorted(w['items'] + w.get('left_over', []), key=lambda i: i['rank']):
            if i['kind'] == 'new page': print('- %s %s' % (i['why'].strip(), i['url']))
            elif i['kind'] == 'new posts': print('- %s' % i['why'].split('.')[0]); [print('    ' + x) for x in i['new'][:15]]
        return
    if flag(a, '--over'):
        for i in w.get('left_over', []): print('- %s: %s %s' % (i['kind'], i.get('url') or i.get('finding', ''), i['why'][:120]))
        return
    n = int(a[0]) if a else 10; o = [i for i in w['items'] if i['state'] == 'open']
    for i in o[:n]:
        print('%d. %s: %s\n   %s' % (i['n'], i['kind'], i.get('url') or i.get('finding') or '', i['why']))
        for s in i.get('new', []): print('   + ' + s)
    print('Update of %s: %d open, %d finished.%s' % (w['started'], len(o), len(w['items']) - len(o), '' if o else ' Run "update" to look for more.'))
    if o and not any(e.get('added', '') >= w['started'] for e in events()): print('No event has been recorded since it began. If something big happened (new model, price, law), do that first: kb.py event')
def close(a, st):
    with Lock():
        w = worklist()
        for i in w['items']:
            if str(i['n']) == a[0]: i['state'] = st; i['note'] = ' '.join(a[1:]); it = i; break
        else: die('no such item')
        atomic(WORK, json.dumps(w, indent=1, ensure_ascii=False))
    if it['kind'] in ('changed page', 'new page'): fetch(it['url'], rebase=True)   # the copy the update compared, so later changes still show
    if it.get('settles'): append(SETTLED, *(dict(k=k, on=str(TODAY)) for k in it['settles']))
    for u in it.get('pages', []): append(PAGES, dict(url=u, unreadable=str(TODAY)))
    if it['kind'] in ('new page', 'new posts') and st == 'done':
        it.setdefault('urls', [it['url']] if it.get('url') else [])
    if it.get('urls'):
        cited = {u for f in findings() for u in f.urls}
        for u in it['urls']:
            if u not in cited: append(PAGES, dict(url=u, skipped='looked over, nothing to add'))
    print(st)
def c_done(a): close(a, 'done')
def c_drop(a):
    if len(a) < 2: die('give a reason')
    close(a, 'dropped')
    w = json.load(open(WORK)); it = [i for i in w['items'] if str(i['n']) == a[0]][0]
    if it['kind'] == 'new page': append(PAGES, dict(url=it['url'], skipped=' '.join(a[1:])))
def c_event(a):
    tags = [tag(t) for t in opt(a, '--about', '').split(',') if t.strip()]
    if len(a) < 2 or not tags or not day(a[0]): die('event DATE "what happened" --about tag,tag')
    if day(a[0]) > TODAY: die('%s has not happened yet. Nothing recorded.' % a[0])
    if unknown(tags): die('Nothing recorded: no finding can carry the tag %s. Tags are in config.json; models are written opus-5.6.' % ', '.join(unknown(tags)))
    append(EVENTS, dict(date=str(day(a[0])), what=a[1], about=tags, added=str(TODAY)))
    global EV; EV = None
    fs = [f for f in findings() if set(f.about) & set(tags)]; none = [t for t in tags if not any(t in f.about for f in fs)]
    if none: print('No finding carries %s. Right for something brand new; otherwise check the spelling with "about TAG".' % ', '.join(none))
    h = [f for f in fs if state(f)[0] == 4]; print('%d findings now marked LOOK AGAIN:' % len(h))
    for f in h: print('  %s %s. %s' % (f.file, f.id, f.title[:90]))
    late = ['%s %s' % (f.file, f.id) for f in fs if f not in h and f.t_status not in ('replaced', 'history')]
    if late: print('%d more carry these tags but were checked on or after %s, so they are not marked: %s' % (len(late), a[0], ', '.join(late[:40])))
def unknown(tags): known = set(CONF.get('tags', [])); return [t for t in tags if known and t not in known and not re.search(CONF.get('model_tags', '$^'), t)]

# ---------- commands: housekeeping
def argued(p):
    """numbers named in a file's own Where sources disagree"""
    d = re.search(r'^## Where sources disagree\b.*?(?=^## |\Z)', open(p).read(), re.M | re.S)
    return ids(d[0], ()) if d else []
def fmt(f):
    p = []
    if not f.id: p.append('no number')
    if not f.source: p.append('no Source line')
    if not f.track: return p + ['no Track line']
    if f.t_status not in STATUSES: p.append('status "%s"' % f.t_status)
    if f.t_from not in FROMS: p.append('from "%s"' % f.t_from)
    if not f.t_by: p.append('no by')
    if not (day(f.t_published) or re.fullmatch(r'\d{4}(-\d\d)?|undated|live|unknown', f.t_published or '')): p.append('published "%s"' % f.t_published)
    if not f.checked or f.checked > TODAY: p.append('checked "%s"' % f.t_checked)
    if not re.fullmatch(r'(30|120|365)d|never', f.t_shelf or ''): p.append('shelf "%s"' % f.t_shelf)
    if f.t_status in ('replaced', 'disputed') and not f.t_see and not (f.t_status == 'disputed' and f.id in argued(f.path)): p.append('%s, but no see:%s' % (f.t_status, ', and not in Where sources disagree' if f.t_status == 'disputed' else ''))
    if f.t_status == 'replaced' and not f.title.startswith('[Replaced'): p.append('replaced, but the title does not say so')
    if f.t_status != 'replaced' and f.title.startswith('[Replaced'): p.append('title says replaced, status does not')
    if unknown(f.about): p.append('tags not on the list: ' + ', '.join(unknown(f.about)))
    if f.t_status == 'history' and f.t_shelf != 'never': p.append('history, so shelf should be never')
    if not f.about: p.append('no about tags')
    if not f.why or len(f.why) < 12: p.append('"Current?" gives no reason')
    return p
SEC = re.compile(r'^## In short\b.*?(?=^## |\Z)', re.M | re.S)
IDS = re.compile(r'\b[A-Z]{1,2}\d{1,2}\b(?:(?:\s*(?:,|;|–|-|\bto\b|\band\b)\s*)+[A-Z]{1,2}\d{1,2}\b)*')
def span(g):
    out = []
    for a, x, b, y in re.findall(r'\b([A-Z]{1,2})(\d+)(?:\s*(?:\bto\b|-|–)\s*([A-Z]{1,2})(\d+))?', g): out += [a + str(i) for i in range(int(x), int(y) + 1)] if y and a == b and int(y) - int(x) < 40 else [a + x]
    return out
def refs(g, names):
    """-> [(file, number)] in a piece of text. file is None for this file's own, '?' when the words before are no file we have."""
    out = []; end = 0
    for m in IDS.finditer(g):
        pre = re.sub(r'\.md$', '', g[end:m.start()].strip(' `,:;(')); end = m.end()
        name = max((n for n in names if pre.endswith(n)), key=len, default=None) or (None if re.search(r'(^|[a-z,;:(]\s*)$', g[:m.start()].rstrip()) and not re.search(r'\w[A-Z]\w*$|\b[A-Z][\w.-]*$', pre) else '?')
        out += [(name, i) for i in span(m[0])]
    return out
def inbrackets(s, names): return [x for g in re.findall(r'[(\[]([^()\[\]]*?\b[A-Z]{1,2}\d+[^()\[\]]*)[)\]]', s) for x in refs(g, names)]
def ids(s, names):
    return [n for g in re.findall(r'\((\d+(?:, \d+| to \d+)*)\)', s) for n in re.findall(r'\d+', g) if len(n) < 3] + [i for n, i in inbrackets(s, names) if not n]
def crossrefs(t, names=()):
    """`File name.md`, A1, B2  or (File name, A1)"""
    return [(n, i) for n, g in re.findall(r'`([^`\n]+?)\.md`[,:]?\s*(?:section\s)?(' + IDS.pattern + ')', t) for i in span(g)] + [x for x in inbrackets(t, names) if x[0] in names]
def summarized():
    s = set(); rn = os.path.join(ROOT, 'Right now.md'); names = tuple(os.path.basename(p)[:-3] for p in topicfiles())
    for p in topicfiles():
        m = SEC.search(open(p).read())
        if m: s |= {(os.path.basename(p)[:-3], i) for i in ids(m[0], names)}
    if os.path.exists(rn): s |= set(crossrefs(open(rn).read(), names))
    return s
def c_check(a):
    n = 0; ALL = {}; total = 0; aged = 0   # aged: pages that only need a fresh look, which is no fault of the change being checked
    def say(w, m):
        nonlocal n; n += 1
        if n <= 400: print('! %s: %s' % (w, m))
    names = {}
    for p in topicfiles():
        b = os.path.basename(p)[:-3]
        if b in names: say(b, 'two files share this name')
        names[b] = p; fs = parse(p); total += len(fs); d = {}
        for f in fs:
            if f.id in d: say(b, 'number %s is used twice' % f.id)
            d[f.id] = f; e = fmt(f)
            if e and f.track: say('%s %s' % (b, f.id or f.title[:40]), '; '.join(e))
        old = [f for f in fs if not f.track]
        if old: say(b, '%d findings have no Track line: %s' % (len(old), ', '.join(f.id or f.title[:40] for f in old)[:200]))
        if not fs: say(b, 'no findings could be read')
        ALL[b] = d
    every = {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(ROOT, '**', '*.md'), recursive=True)}
    for b, d in ALL.items():
        for f in d.values():
            for name, i in refs(f.t_see or '', ALL):
                if i not in ALL.get(name or b, {}): say('%s %s' % (b, f.id), 'see: %s is not there' % f.t_see)
    for p in topicfiles() + glob.glob(os.path.join(ROOT, '*.md')) + glob.glob(P('*.md')):
        t = open(p).read(); b = os.path.basename(p)[:-3]
        for name, i in sorted(set(crossrefs(t, tuple(ALL)))):
            if name not in every and b != 'How findings are written': say(b, 'points to %s.md, which is not there' % name)
            elif name in ALL and i not in ALL[name]: say(b, 'points to %s %s, which is not there' % (name, i))
        m = SEC.search(t)
        if b in ALL and not m: say(b, 'no "In short"')
        bad = []
        if m and b in ALL:
            wh = re.search(r'\d{4}-\d\d-\d\d', m[0]); wh = day(wh[0]) if wh else None
            for i in ids(m[0], tuple(ALL)):
                f = ALL[b].get(i)
                if i.isdigit() and '1' not in ALL[b]: continue
                if not f: bad.append('%s is not there' % i)
                elif f.t_status == 'replaced': bad.append('%s has been replaced' % i)
        if b == 'Right now':
            for name, i in crossrefs(t, tuple(ALL)):
                f = ALL.get(name, {}).get(i)
                if f and (f.t_status == 'replaced' or state(f)[0] >= 3): bad.append('%s %s: %s' % (name, i, state(f)[1]))
            aged += bool(bad)
        if bad: say(b + ' summary', '; '.join(bad[:8]))
    if n > 400: print('%d more not shown; fix these first.' % (n - 400))
    print('%d findings in %d files. %s' % (total, len(names), 'No problems.' if not n else '%d problem%s.' % (n, 's' * (n > 1)))); return n - aged
def scope(t):
    m = re.search(r'^# .+?\n+(.*?)(?=\n\n|\n#)', t, re.S); s = re.sub(r'\s+', ' ', m[1]) if m else ''
    s = re.sub(r'[*`|]', '', s)
    return s if len(s) < 230 else re.sub(r'\s\S*$', '', s[:225]) + '…'
def c_index(a):
    out = ['# Index', '', 'Every topic file, one line each. Made by `kb.py index` on %s; do not edit by hand. "Look again" counts findings that may be out of date.' % TODAY, '']; cur = None; tot = 0
    for p in topicfiles():
        d = os.path.basename(os.path.dirname(p)); t = open(p).read(); fs = parse(p); tot += len(fs)
        if d != cur: out += ['', '## ' + d, '', '| File | What it covers | Findings | Newest source | Look again |', '|---|---|---|---|---|']; cur = d
        ds = sorted(x for x in (f.t_published or '' for f in fs) if day(x))
        out.append('| [%s](%s) | %s | %d | %s | %d |' % (os.path.basename(p)[:-3], urllib.parse.quote(os.path.relpath(p, ROOT)), scope(t), len(fs), ds[-1] if ds else '', sum(state(f)[0] > 0 for f in fs)))
    out[2] += ' %d findings.' % tot
    atomic(os.path.join(ROOT, 'Index.md'), '\n'.join(out) + '\n'); print('Index.md rebuilt: %d findings' % tot)
def c_pages(a):
    ur = flag(a, '--unread'); pages = merged(PAGES); cited = {u for f in findings() for u in f.urls}; q = ' '.join(a).lower()
    rs = unread(pages, cited) if ur else list(pages.values()); rs = [r for r in rs if q in (r['url'] + ' ' + r.get('title', '') + ' ' + r.get('feed', '')).lower()]
    for r in rs[:600]: print(r['url'], '|', r.get('title', ''), '|', r.get('published', ''), '|', 'skipped: ' + r['skipped'] if r.get('skipped') else '')
    print(len(rs), 'pages' + ('; only the first 600 are listed, so add a site or word to narrow it' if len(rs) > 600 else ''))
def c_stats(a):
    fs = findings(); pages = merged(PAGES); cited = {u for f in fs for u in f.urls}
    def tally(k): 
        d = {}
        for f in fs: d[f.get(k) or 'none'] = d.get(f.get(k) or 'none', 0) + 1
        return ', '.join('%s %d' % x for x in sorted(d.items(), key=lambda x: -x[1])[:12])
    print('%d findings in %d files, from %d pages' % (len(fs), len(topicfiles()), len(cited))); print('%d current findings have no "Find on page" words, so an update cannot see when their page changes' % sum(not f.anchors and f.t_status not in ('replaced', 'history') for f in fs))
    print('status: ' + tally('t_status')); print('from: ' + tally('t_from')); print('need another look: %d' % sum(state(f)[0] > 0 for f in fs))
    fd = {}
    for u, r in pages.items():
        if not r.get('feed'): continue
        x = fd.setdefault(r['feed'], [0, 0, 0]); x[0] += 1; ak = u in cited or bool(set(r.get('aka', [])) & cited); x[1] += ak; x[2] += bool(r.get('skipped')) and not ak
    for k, (n, c, s) in sorted(fd.items(), key=lambda x: -x[1][0]): print('  %-34s %5d pages known, %4d used, %4d set aside, %5d unread' % (k, n, c, s, n - c - s))
def c_backup(a):
    d = P('backups'); os.makedirs(d, exist_ok=True); z = os.path.join(d, dt.datetime.now().strftime('%Y-%m-%d %H%M') + '.zip')
    with zipfile.ZipFile(z + '.part', 'w', zipfile.ZIP_DEFLATED) as f:
        for r, ds, fs in os.walk(ROOT):
            ds[:] = [x for x in ds if x not in ('backups', '.git')]
            for x in fs:
                try: x == '.DS_Store' or f.write(os.path.join(r, x), os.path.relpath(os.path.join(r, x), ROOT))
                except FileNotFoundError: pass   # another session's temporary file
    os.replace(z + '.part', z); zs = sorted(glob.glob(os.path.join(d, '20*.zip'))); first = {}
    for o in zs: first.setdefault(os.path.basename(o)[:10], o)
    for o in set(zs) - set(list(first.values())[-5:]) - set(zs[-2:]): os.remove(o)   # the first of each of the last five days, and the two newest; others named by hand stay
    print('Backup: 0 System/backups/' + os.path.basename(z))

def opt(a, k, d):
    if k in a and a.index(k) + 1 == len(a): die(k + ' needs a value after it')
    if k in a: i = a.index(k); v = a[i + 1]; del a[i:i + 2]; return v
    return d
def flag(a, k):
    if k in a: a.remove(k); return True
    return False
if __name__ == '__main__':
    if len(sys.argv) < 2 or 'c_' + sys.argv[1] not in globals(): print(__doc__); sys.exit(0 if len(sys.argv) < 2 else 1)
    if len(sys.argv) - 2 < dict(search=1, show=2, about=1, who=1, fetch=1, verify=1, skip=1, done=1, drop=2, event=2).get(sys.argv[1], 0):
        die('Not enough after "%s":\n' % sys.argv[1] + '\n'.join(l for l in __doc__.split('\n') if re.search(r'(^  |\| )%s\b' % sys.argv[1], l)))
    out = globals()['c_' + sys.argv[1]](sys.argv[2:])
    if sys.argv[1] == 'check' and out: sys.exit(1)   # so the automatic check on GitHub fails
