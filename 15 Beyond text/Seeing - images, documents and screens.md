# Seeing - images, documents and screens

How AI models take in pictures, PDFs, charts, handwriting and video, how well they do it, and where they misread. Making pictures is in "Image and video generation". Agents that click through a screen are in "Computer use, browsers and always-on assistants". Medical scans in practice belong in "Medicine and health care", and depth and robot vision in "World models and simulated worlds" and a file on robots and self-driving that is not written yet.

## In short

As of 2026-12-28.

- **What has been achieved.** On standard text-recognition tests the leading models score about as well as people do (C1). The best models have nearly closed several tests that embarrassed them at the start of 2026. Claude Opus 5.6 is the only model listed above the average person at reading analog clocks on one small test (C2). On a hard test of professional charts, the best score without tools was 45% in July; in December Anthropic reported about 78% for its own Opus 5.6 and Sonnet 5.6 (C3).
- **"AI can't read a clock" is out of date, but only for the newest models.** Cheaper and older ones still fail (C2). Check which model a claim was made about: many famous failures were shown on models from 2023 to early 2026, and no separate score for today's models was found on those tests (E1 to E7).
- **What is still weak.** Messy handwriting, above all handwritten tables (D5). Values that must be judged by eye from a chart (D3, D4). Depth and exact geometry (C1). Tracing and repeated looking without tools (C5). Rare scripts (D8). Linked questions about videos of around ten minutes (G1). Most of these were measured before the newest models came out.
- **Errors look right.** On handwriting, most model errors were likely-sounding guesses, while people more often left a gap (D5). Models also let what they know override what is shown (E5). Check names, numbers and odd wording against the picture itself.
- **A model may not tell you the picture is missing.** Models from late 2025 described images that were never attached more than 60% of the time on average (E7). No re-test on today's models was found. If an upload could have failed, ask for a detail only the picture shows.
- **Claude may see a smaller picture than you sent.** Images are shrunk to fit a size limit (B1). In the API, a PDF page gets the lower limit on every model, so for a dense page, a sharp image or a crop can carry more detail than the PDF (B2). Ask for pixel positions only against the resized image (B3).
- **Send page images for questions, text for search.** Page images beat extracted text for answering questions about PDFs of up to 50 pages, though they cost more and take longer (D1). For finding the right scientific paper in a large collection, text beat page images (D2).
- **Tools help, but why is disputed.** Letting a model crop, zoom and run code raises scores a lot on some tests (C3, C5), though less for the newest Claude models (F5). Two academic studies find that many zooms do not affect the answer (F2) and that, in open models, the gain comes mainly from recovering lost resolution (F3). Start with a sharp image and a good model.
- **One benchmark does not say how well a model sees.** Rankings change from test to test (C2, C5, C6), and much of the score on some popular tests can be earned with no image at all (E8). Test on your own pictures, and include a run with the image removed.
- **Claude does not take video.** Its documentation lists still images only, so video has to be sent as frames (B5). Gemini and, since 11 December, GPT-6.3 Astra take video directly. GPT-6.3 Astra and the newer Gemini models can choose which moments to inspect (G2, G3).

## Where sources disagree

**Is reading solved?** The MBZUAI study finds the leading models level with people, or up to about four points behind, on text recognition and slightly above them on documents and charts (C1). WildHandBench finds people ahead on messy handwriting (D5), and ParseBench-2 finds general models much weaker on chart data than on tables (D4). Mostly they test different things: standard benchmark questions, against messy pages and complete extraction. One set of real, messy pages with human scores, run on the newest models, would settle it.

**Do zoom and code tools make models see better?** Google reports a steady 5 to 10% gain (F1), and scores from Anthropic and the ActiveVision team rise with tools, often sharply (C3, C5, F5). Two academic studies find that many zooms have no effect on the answer, or mainly make up for lost resolution (F2, F3). Google and Anthropic tested their own closed products; F3 tested open models, and F2's abstract does not name its six. Those tools also include running code, which is more than cropping. Swapping the returned crops for wrong ones on a closed frontier model would settle it.

**Do models see at all?** Gary Marcus, citing the Stanford missing-image study, says models still lack visual understanding, and that many jobs needing it probably are not at risk until entirely new techniques arrive (H1). Later results on clocks, charts and children's puzzles show large gains from ordinary model releases (C2, C3, C4). The Stanford point still stands that a high score is not proof of sight (E8). Re-running its no-image test on late-2026 models would help most.

**Where is the bottleneck, the eye or the language model?** One line of work blames the image encoder, which cannot tell some pictures apart (E1). Another finds the information present but unused by the language model (E2, E3). Both can be true, for different kinds of detail. All of it was done on older or open models.

## Findings

### A. How a picture gets into a language model

#### A1. A vision transformer reads an image as a sequence of small square patches
- **Track:** status: current | by: Google Research (Alexey Dosovitskiy and others) | from: expert | published: 2020-10-22 | checked: 2026-12-28 | shelf: never | about: vision, transformers, architectures
- **What it says:** The Vision Transformer cuts an image into fixed-size squares, turns each into a list of numbers, adds a marker for its position, and feeds the sequence to an ordinary transformer as if the squares were words. It has less built-in knowledge of images than earlier networks, and needed 14 to 300 million training images before that stopped being a handicap. This is why image size is counted in patches or "visual tokens" today (B1).
- **Source:** An Image is Worth 16x16 Words, https://arxiv.org/pdf/2010.11929, introduction and method. Parts read.
- **Kind:** measured. Google's own research, on image classification only.
- **Current?** Patches are still the unit vendors document and bill by (B1, B4).
- **Find on page:** "split an image into fixed-size patches"

#### A2. CLIP learned to see by matching pictures to captions, and was weak at counting from the start
- **Track:** status: current | by: OpenAI (Alec Radford and others) | from: expert | published: 2021-02-26 | checked: 2026-12-28 | shelf: never | about: vision, embeddings, pretraining
- **What it says:** CLIP trained an image reader and a text reader together on 400 million pictures and captions from the web, pulling true pairs together and pushing wrong pairs apart. It matched a standard 2015 network on ImageNet without using that test's 1.28 million labels. The authors also reported trouble with abstract tasks such as counting objects. Many later models used CLIP as their eyes, so details that captions leave out tended to be what those models saw poorly (E1).
- **Source:** Learning Transferable Visual Models From Natural Language Supervision, https://arxiv.org/html/2103.00020, abstract and limitations. Parts read.
- **Kind:** measured. OpenAI's own model.
- **Current?** A foundation result. The link to later models' weaknesses is argued in E1.
- **Find on page:** "such as counting the number of objects"

#### A3. The simple recipe: an image reader, one small connector, and an existing language model
- **Track:** status: current | by: University of Wisconsin-Madison and Microsoft Research (Haotian Liu and others) | from: expert | published: 2023-04-17 | checked: 2026-12-28 | shelf: never | about: vision, architectures, post-training
- **What it says:** LLaVA took the output of a frozen CLIP model, passed it through one trainable layer into the language model's own word space, and let the model read it alongside the text. It was then tuned on 158,000 instruction examples written by a text model from descriptions of images. This showed that a language model could be given sight fairly cheaply.
- **Source:** Visual Instruction Tuning, https://arxiv.org/html/2304.08485, "Architecture" and "Training". Parts read.
- **Kind:** measured. Academic and Microsoft research.
- **Current?** Still a common design, though not the only one (A4). The leading closed labs do not publish theirs in detail.
- **Find on page:** "a simple linear layer to connect image features"

#### A4. A model needs parts devoted to vision, but they need not be trained first
- **Track:** status: current | by: Meta | from: expert | published: 2026-11-13 | checked: 2026-12-28 | shelf: 365d | about: vision, architectures, pretraining
- **What it says:** Meta trained matched models from scratch to separate three choices that usually come bundled. Starting from an image reader trained in advance gave no advantage over training it jointly. Removing dedicated vision parts altogether hurt visual understanding, even when the main model was enlarged to compensate. Those parts could also sit inside the early layers of the main model, not in front of it.
- **Source:** Unbundling Multimodal Vision Encoding, https://ai.meta.com/research/publications/unbundling-multimodal-vision-encoding/. Abstract only.
- **Kind:** measured. Meta's own research.
- **Current?** Recent. No outside repeat was seen.
- **Find on page:** "What matters instead is dedicated vision capacity"

#### A5. A page stored as a picture can take about a tenth of the tokens, at the cost of some wrong characters
- **Track:** status: current | by: DeepSeek (Haoran Wei and others) | from: expert | published: 2025-10-21 | checked: 2026-12-28 | shelf: 365d | about: vision, tokens, long-context, deepseek
- **What it says:** DeepSeek squeezed page images into a few vision tokens and had a second model read the text back. When the text held up to 10 times as many tokens as the image code, 97% was decoded correctly. At 20 times, about 60%. The authors suggest it as a way to fit more into long contexts. It loses information, so it suits material where a wrong character does little harm.
- **Source:** DeepSeek-OCR: Contexts Optical Compression, https://arxiv.org/abs/2510.18234. Abstract only.
- **Kind:** measured. DeepSeek testing its own model; preprint.
- **Current?** A research result. No independent repeat was seen.
- **Find on page:** "decoding (OCR) precision of 97%"

### B. What actually reaches the model when you send a file

#### B1. Claude shrinks pictures to fit two limits, and the less obvious one usually bites first
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: vision, api, tokens, limits
- **What it says:** Claude counts one visual token per 28 by 28 pixel patch. Claude 4.7 and later allow a longest side of 2,576 pixels and 4,784 tokens. Older models allow 1,568 of each. An image over either limit is scaled down first. On the older tier a 1920x1080 screenshot becomes 1456x819, and an A4 page scanned at 130 DPI becomes 924x1307 although both its sides were under the limit. Small text can become unreadable this way. In the API, setting "oversized_image" to "error" makes such a request fail instead of shrinking silently.
- **Source:** Coordinates and bounding boxes, https://platform.claude.com/docs/en/build-with-claude/vision-coordinates, "How Claude resizes and pads images" and "Turn resizing into an error with transformations". Vision, https://platform.claude.com/docs/en/build-with-claude/vision, "Resolution and token cost".
- **Kind:** documented. Anthropic on its own API.
- **Current?** Live pages read today. Costs and request limits are in `Building on the Claude Platform.md`, C6.
- **Find on page:** "resizes to 1456×819, not 1568×882" "Claude 4.7 and later models"

#### B2. A PDF page gets the lower size limit on every Claude model, so a dense page may be sharper as an image
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: vision, api, tokens, limits
- **What it says:** Claude receives each PDF page twice: as extracted text and as a picture. The picture uses at most 1,568 visual tokens on every model, including those that accept larger images. By this library's arithmetic, the same A4 page sent as a separate image to Claude 4.7 or later can carry about three times as many pixels. That matters for small print, dense charts and handwriting, where the extracted text does not help. For ordinary digital PDFs the text layer covers it.
- **Source:** PDF support, https://platform.claude.com/docs/en/build-with-claude/pdf-support, the section on how PDF costs are estimated. Limits from B1.
- **Kind:** documented. The advice to send an image is this library's inference, not Anthropic's, and was not tested.
- **Current?** Live page read today. In the Claude app, long PDFs may be read as text only: `Organizing files and knowledge.md`, B3.
- **Find on page:** "at most 1,568 visual tokens on every model"

#### B3. Claude's positions refer to the resized picture, and each vendor counts positions differently
- **Track:** status: current | by: Anthropic; Google | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: vision, api, google
- **What it says:** Asked where something is, Claude answers in pixels from the top left of the image after any shrinking. Resize the image yourself first, or scale the answer back. Claude also pads images on the right and bottom to a multiple of 28 pixels; scale by the size without the padding. Anthropic calls the positions approximate and says to verify them. The scaling method does not work for PDFs, whose page size you cannot control. Gemini instead returns positions on a 0 to 1000 scale, with the vertical value first, so code written for one gives wrong boxes with the other.
- **Source:** Coordinates and bounding boxes, https://platform.claude.com/docs/en/build-with-claude/vision-coordinates. Vision, https://platform.claude.com/docs/en/build-with-claude/vision, "Limitations", for "approximate". Image understanding, https://ai.google.dev/gemini-api/docs/image-understanding.md.txt, object detection.
- **Kind:** documented. Each maker on its own product; neither gives an accuracy figure.
- **Current?** Live pages read today. Screenshots for computer use follow stricter rules: `Building on the Claude Platform.md`, D25.
- **Find on page:** "pixel positions in the image Claude processes" "normalized to 0-1000"

#### B4. Other vendors shrink pictures too, and have a setting for more detail
- **Track:** status: current | by: OpenAI; Google | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: vision, api, openai, google, tokens
- **What it says:** OpenAI counts 32 by 32 pixel patches on some models and shrinks images to a budget set by the "detail" level. It advises "original" for text recognition, small objects and computer use. Gemini 3 and 4 spend a set number of tokens per image: 1,120 by default and up to 2,240 at the highest setting. For PDFs Google recommends the medium setting and says going higher rarely improves reading of standard documents.
- **Source:** Images and vision, https://developers.openai.com/api/docs/guides/images-vision.md, "Patch-based image tokenization". Media resolution, https://ai.google.dev/gemini-api/docs/media-resolution.md.txt, token counts and recommended settings.
- **Kind:** documented. Makers on their own products.
- **Current?** Live pages read today.
- **Find on page:** "covering them with 32px x 32px patches" "quality typically saturates at"

#### B5. Claude takes still images only: no video, and only the first frame of an animation
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: vision, video, api, claude-lineup
- **What it says:** Claude accepts JPEG, PNG, GIF and WebP images, and uses only the first frame of an animated one. The model overview lists text and images as the inputs for all current models. To have Claude work on a video, pull out frames and send them as images, with a transcript for the sound. It also receives no hidden file data such as the date or place a photo was taken.
- **Source:** Vision, https://platform.claude.com/docs/en/build-with-claude/vision, "Supported formats" and FAQ. Models overview, https://platform.claude.com/docs/en/about-claude/models/overview.
- **Kind:** documented. The pages do not say "no video" outright; that is read from the list of inputs. The frames advice is this library's.
- **Current?** Live pages read today. Anthropic has tested Claude on laboratory video (G4).
- **Find on page:** "only the first frame is used" "support text and image input"

#### B6. Makers' own lists of weak spots agree: small or rotated text, exact position, and counting
- **Track:** status: current | by: Anthropic; OpenAI | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: vision, accuracy, openai, claude-lineup
- **What it says:** Anthropic warns of mistakes on low-quality, rotated or tiny images (under 200 pixels), approximate positions, and approximate counts of many small objects. It says Claude cannot tell whether a picture was made by AI, and will not name people. OpenAI adds non-Latin text, graphs that depend on color or dashed lines, chess positions, and panoramic or fisheye pictures. Both say not to rely on their models for medical scans such as CTs.
- **Source:** Vision, https://platform.claude.com/docs/en/build-with-claude/vision, "Limitations". Images and vision, https://developers.openai.com/api/docs/guides/images-vision.md, "Limitations".
- **Kind:** documented. No figures, and not tied to one model.
- **Current?** Live pages. Some items may lag behind the newest models (C2, C3).
- **Find on page:** "Claude cannot determine whether an image is AI-generated" "may misinterpret rotated or upside-down text"

### C. How well models see in late 2026

#### C1. General models score about level with people on text-recognition tests, but trail specialist programs on exact geometry
- **Track:** status: partly | by: MBZUAI and Apertix (Hanoona Rasheed, Salman Khan and others) | from: expert | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: vision, benchmarks, frontier-lineup | see: D4, D5
- **What it says:** Six models (GPT-6 Astra, Claude Fable 5, Kimi K3, Gemini 3.1 Pro, Qwen 3.8-Max, Muse Spark 1.3) were tested on 34 visual skills. All scored 93.7 to 98.1 on text recognition (people 98.0) and 89.5 to 92.8 on documents and charts, slightly above people. Skills differed far more on finding objects: GPT-6 Astra and Qwen scored 87.0 to 89.1, above a specialist program's 78.4, while the other four scored 31.1 to 69.7. Depth, exact 3D shape, faithful photo repair, marking objects frame by frame in video, and naming cell types in microscope images were still behind specialists.
- **Source:** Hard Vision, Easy Vision: What GPT-6 Astra Reveals Across Computer Vision, https://arxiv.org/html/2609.35718, sections 3, 4 and 5. Results read; not every table.
- **Kind:** measured. A preprint. Human and specialist scores come from the individual benchmarks, not a new study. Several tests are pooled into each skill, so results on a single test (such as those in E3 and E5) are not shown.
- **Current?** Holds for standard benchmark questions. Messy handwriting and full chart extraction show larger gaps (D4, D5). Opus 5.5 and 5.6, Gemini 4 and GPT-6.3 were not tested.
- **Find on page:** "OCR comes closer to human-level performance" "the remaining models score considerably lower (31.1"

#### C2. One model, Claude Opus 5.6, now beats the average person at reading analog clocks; older and cheaper ones still fail
- **Track:** status: current | by: ClockBench (Alek Safar) | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: vision, benchmarks, leaderboards, opus-5.6, fable-5.2, gpt-6.3-astra
- **What it says:** ClockBench asks 720 questions about 180 clocks, including adding time, turning the hands and changing time zone. Only one model is above the human average. Claude Opus 5.6 at top effort scores 96.1%, against 90.7% for the average person and 95% for the best person. Fable 5.2 scores 87.8%, Gemini 4 Carbon and GPT-6.3 Astra 85%, and Opus 5.5 77.2%. Lower down, Gemini 3.1 Pro has 32.2% and Claude Opus 4.7 15%. Stanford's 2026 AI Index had reported a best score of 50.6%.
- **Source:** ClockBench, https://clockbench.ai/, leaderboard. Read in full. AI Index 2026, https://hai.stanford.edu/ai-index/2026-ai-index-report/technical-performance, highlights.
- **Kind:** measured. One person's small benchmark with 36 clock faces, mostly run at top effort. A sample is public, so newer models may have trained on similar items.
- **Current?** Live leaderboard read today. It replaces the 50.6% figure still widely quoted.
- **Find on page:** "Claude Opus 5.6 Max" "analog clocks correctly 50.6% of the time"

#### C3. On hard professional charts, the best reported score without tools went from 45% in July to 78% in December, by Anthropic's own testing
- **Track:** status: current | by: Surge AI; Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 30d | about: vision, benchmarks, system-cards, opus-5.6, sonnet-5.6, opus-5.5, fable-5.2, gpt-5.6
- **What it says:** Chartography has 100 tasks on charts such as survival curves, contour maps and 3D surfaces. In July the best model, GPT-5.6 Sol, scored 45.0% without tools. Anthropic reports 77.8% for Opus 5.6 and 78.2% for Sonnet 5.6 without tools, and 92.0% and 89.4% with cropping and code. Opus 5.5 scored 64.4% and 89.0%. To test for memorized answers Anthropic redrew all 100 charts with new data; all five models scored higher, not lower, though the redrawn charts may differ in difficulty, so this does not settle it.
- **Source:** Claude Opus 5.6 and Sonnet 5.6 system card, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, section 8.13.1. Chartography paper, https://arxiv.org/pdf/2608.10677, results. Those parts read.
- **Kind:** measured. The December scores are Anthropic testing its own models at top effort, averaged over five runs. Surge kept only tasks that at least one leading model had failed, which lowers scores. No human score was found.
- **Current?** Surge's live board (https://surgehq.ai/benchmarks/chartography) shows GPT-6.3 Astra at 92.3% and Opus 5.6 at 91%. It lists GPT-5.6 Sol at 78.6%, far above July's 45.0%, so it appears to count tool use; do not compare it with no-tools figures.
- **Find on page:** "Opus 5.6 scored 77.8% without tools and 92.0% with tools" "the best configuration reaches only 45.0% mean pass@1"

#### C4. On puzzles small children can do, models went from half the adult score to close to it within a year
- **Track:** status: current | by: UniPat AI and others (Liang Chen and others); xbench | from: expert | published: 2026-01-10 | checked: 2026-12-28 | shelf: 120d | about: vision, benchmarks, gpt-6-astra, opus-5.5
- **What it says:** BabyVision has 388 puzzles that need little language, such as following a line or spotting a difference. In January the best model, Gemini 3 Pro Preview, scored 49.7% against 94.1% for adults, and was behind six-year-olds. In September xbench, one of the groups behind the test, scored GPT-6 Astra at 88.92%, with Gemini 3.7 Flash next at 73.45%. A score-collecting site lists Opus 5.5 at 97.7% and GPT-6 Astra at 96.6% with tools; those are a different setup.
- **Source:** BabyVision, https://arxiv.org/html/2601.06521, abstract and results. xbench Leaderboard Update (Sept 2026), https://xbench.substack.com/p/leaderboard-update-sept-2026. BenchmarkList, https://benchmarklist.com/benchmarks/babyvision/.
- **Kind:** measured. The paper is a preprint; whether xbench used the same settings was not checked; the with-tools scores are second-hand.
- **Current?** No no-tools score for Claude 5.5 or later was found.
- **Find on page:** "falling well behind the average adult score of 94.1" "Astra takes first at 88.92"

#### C5. Puzzles that need repeated looking: the best model went from 11% to 77% in months, and Claude scores far lower without tools
- **Track:** status: current | by: University of Southern California (Jiarui Zhang and others) | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: vision, benchmarks, gpt-6-astra, opus-5.5, sonnet-5.5, fable-5.1
- **What it says:** ActiveVision's 85 items, such as tracing a path or counting tangled loops, cannot be solved at a glance. At release in July the best model solved 10.6%; three people averaged 96.1%. The board now shows GPT-6 Astra at 76.5% without tools. Claude Opus 5.5 and Sonnet 5.5 reach 41.2%, and Fable 5.1 15.3%. When run as agents that can write and run code, the gap narrows: Astra 91.8%, Opus 5.5 82.4%, Sonnet 5.5 78.8%, Fable 5.1 76.5%.
- **Source:** ActiveVision, https://activevision.dev/, both leaderboards. Paper, https://arxiv.org/abs/2607.16165, abstract.
- **Kind:** measured. Academic; 85 items and three human participants.
- **Current?** Live board. Claude 5.6 models, Gemini 4 and GPT-6.3 were not on it.
- **Find on page:** "gpt-6-astra xhigh 65 / 85 76.5%" "Opus 5.5Claude Code xhigh + tools 70 / 85 82.4%"

#### C6. On single-skill looking questions no model reached 60% in July 2026, and not seeing things that aren't there was, on average, the weakest skill
- **Track:** status: partly | by: Moonshot AI (Zichao Lin and others) | from: expert | published: 2026-07-27 | checked: 2026-12-28 | shelf: 120d | about: vision, benchmarks, hallucination, moonshot, gpt-5.6, fable-5 | see: C5
- **What it says:** PerceptionBench has 3,000 questions, each testing one skill such as counting, depth or comparison. Of 16 models, GPT-5.6 Sol led with 59.7%, then Kimi K3 with 58.5% and Claude Fable 5 with 57.2%. Models with similar totals had very different strengths. Many correct answers were not repeated when the same question was asked again, so one good answer proves little.
- **Source:** PerceptionBench: Evaluating Atomic Visual Perception in Multimodal Large Language Models, https://arxiv.org/html/2607.24957v1, abstract, results and limitations. Scores also at https://github.com/MoonshotAI/PerceptionBench.
- **Kind:** measured. A preprint by a lab that sells one of the ranked models. Questions were built from where leading models failed, which pushes scores down.
- **Current?** Shown on mid-2026 models. Other looking tests have jumped since (C5); this one was not re-run in what was read.
- **Find on page:** "no model reaches 60% accuracy" "perception-related hallucination is the weakest capability"

#### C7. Finding a named button on a crowded professional screen went from under 20% to over 90% on one test
- **Track:** status: current | by: OpenAI; the ScreenSpot-Pro authors | from: expert | published: 2026-09-03 | checked: 2026-12-28 | shelf: 120d | about: vision, computer-use, benchmarks, gpt-6-astra, fable-5
- **What it says:** ScreenSpot-Pro asks a model to locate a control in high-resolution screenshots of professional software. When it came out in 2025 the best existing model scored 18.9%, and the authors' own method of narrowing the search step by step reached 48.1%. OpenAI reports 92.7% for GPT-6 Astra without tools, 76.9% for GPT-5.6 Sol and 87.3% for Claude Fable 5. Finding a button is only one step; whole tasks fail far more often (see "Computer use, browsers and always-on assistants", B4 and B7).
- **Source:** GPT-6 Astra, https://openai.com/index/gpt-6-astra/, "Computer Use" table. ScreenSpot-Pro, https://arxiv.org/abs/2504.07981, abstract.
- **Kind:** measured. A company scoring its own model and a rival. By its footnote the Fable figure was measured on Mythos, the version with fewer safeguards.
- **Current?** Newer Claude, Gemini and GPT models are not in the table.
- **Find on page:** "ScreenSpot-Pro (no tools)" "with the best model achieving only 18.9%"

#### C8. The best-known picture exam is near its estimated human ceiling, which says less than it seems
- **Track:** status: current | by: Benchmark Almanac, from MMMU's official leaderboard | from: outside | published: 2026-12-16 | checked: 2026-12-28 | shelf: 30d | about: vision, benchmarks, leaderboards, gpt-5.6
- **What it says:** MMMU-Pro asks college-level questions about pictures. It was built by removing questions a text-only model could answer and raising the choices from four to ten. The official board is led by a product called Chance Vision 1.5 Pro at 88.4%; the best mainstream model on it, GPT-5.6 Sol with tools, has 84.6%. The paper puts medium human experts at 80.8 and high ones at 85.4. A Stanford study still found leading models keeping much of their score with no picture (E8).
- **Source:** MMMU-Pro leaderboard and scores, https://www.benchmarkalmanac.com/benchmarks/mmmu-pro/. Parts read. MMMU-Pro, https://arxiv.org/html/2409.02813, for the design and human estimates.
- **Kind:** reported. An aggregator copying a board where entrants submit their own scores. The official page could not be read directly.
- **Current?** Refreshed 27 December 2026. The newest models are not on the board.
- **Find on page:** "GPT-5.6 Sol leads with 84.6%" "filtering out questions answerable by text-only models"

### D. Documents, charts and handwriting

#### D1. For questions about visual PDFs, page images beat extracted text, and each gets some right that the other misses
- **Track:** status: current | by: ServiceNow (Nikhil Reddy Pottanigari and others) | from: expert | published: 2026-09 | checked: 2026-12-28 | shelf: 365d | about: vision, rag, context, gpt-5.4, gemini-3.1
- **What it says:** Four GPT-5.4 and Gemini 3.1 models answered questions on ServiceNow's own knowledge base and a public set of long PDFs. For documents of up to 50 pages, images won at every length: given the whole document, they averaged about 0.70 against 0.63 for text on the company set and 0.66 against 0.57 on the public one. Text was faster and cheaper, more so as documents grew. The two disagreed on roughly a fifth to a quarter of questions. Sending both helped the GPT models by about 5 points on the company set when they were given only the relevant pages, and could hurt Gemini Pro. Past a 50-image limit the extra pages were cut off, and image accuracy fell below text.
- **Source:** Text, Pixels, or Both?, https://arxiv.org/html/2609.22628v1. Results, discussion and appendix C read.
- **Kind:** measured. Preprint; two vendors, one private corpus, graded by a model. The text came from the company's own reading software, which the authors say is not the best available and may explain part of the gap.
- **Current?** Recent. No Claude model was tested. For search, the answer reverses (D2).
- **Find on page:** "text and images disagree on roughly a fifth to a quarter"

#### D2. For finding the right scientific paper, indexing pages as pictures did worse than indexing text
- **Track:** status: current | by: Duke University (Ghazal Khalighinejad and others) | from: expert | published: 2026-04 | checked: 2026-12-28 | shelf: 365d | about: rag, vision, embeddings, search
- **What it says:** Across 8,210 papers and 547 checked queries, storing each page as a picture was consistently worse than storing text, even for queries about figures. Text from ordinary PDF tools was nearly as good as the papers' original source files. The best approach was text plus written descriptions of the figures and tables.
- **Source:** Document-as-Image Representations Fall Short for Scientific Retrieval, https://arxiv.org/html/2604.18508. Introduction and results read.
- **Kind:** measured. Preprint; text-heavy papers and machine-written queries. The authors note that images still help where no reliable text exists, as with scans.
- **Current?** Recent. It is about finding a document, not reading one (D1).
- **Find on page:** "Document-as-image is consistently suboptimal"

#### D3. Chart mistakes are mostly in the seeing, often the right curve and formula with a wrong value
- **Track:** status: current | by: Surge AI; University of Texas at Austin | from: outside | published: 2026-08-11 | checked: 2026-12-28 | shelf: 365d | about: vision, accuracy, benchmarks, gemini-3.1, gpt-5.6
- **What it says:** Surge found that failures clustered in the visual steps. Models often picked the right curve and method, then misjudged one position. They also missed thin or faint lines, treated uneven scales as even, and snapped to a nearby printed label. When the other steps are correct, the error is easy to miss. The separate ChartMuseum test shows the same split: Gemini 3.1 Pro scored 95.1% on questions answerable from text and 74.3% on those needing the eye, where people score 98.2%.
- **Source:** Chartography, https://arxiv.org/pdf/2608.10677, section 5.4. ChartMuseum leaderboard, https://chartmuseum-leaderboard.github.io/. Those parts read.
- **Kind:** measured. The error types are the authors' reading of failed answers, not a count.
- **Current?** Scores have since risen (C3). The kinds of error were not re-studied on the newest models.
- **Find on page:** "Right feature, incorrect value" "98.2% on the visual reasoning questions"

#### D4. General models are much weaker at pulling numbers out of a chart than at reading a table, so ask for the data points outright
- **Track:** status: current | by: LlamaIndex (Pierre-Loïc Doulcet and others) | from: outside | published: 2026-11-12 | checked: 2026-12-28 | shelf: 120d | about: vision, accuracy, model-choice, pricing, opus-5.5, gemini-4-argon
- **What it says:** ParseBench-2 tests turning 4,317 business pages into data. Claude Opus 5.5, the best general model, scored 94.1 on tables and 74.1 on charts. Several tools described a chart without giving its numbers. The best specialist program had almost no such gap (94.6 and 92.6). It scored 90.1 overall at $0.028 a page; Opus 5.5 scored 85.7 at $0.065. Opus 5.5 was slightly ahead on plain text (92.7 against 90.3).
- **Source:** ParseBench-2: Severity-Aware Evaluation of Document Parsing, https://arxiv.org/html/2611.17400, table 2 and key findings.
- **Kind:** measured. LlamaIndex sells the winning program and wrote the scoring rules. Default settings; preprint. The advice in the title is this library's.
- **Current?** Six weeks old. Opus 5.6 was not tested.
- **Find on page:** "compared with 85.7 for the best direct vision model" "describe charts without extracting their data"

#### D5. On messy handwriting people still beat models overall, and models' mistakes read as fluent text
- **Track:** status: current | by: Jun Zhang and others | from: expert | published: 2026-08-24 | checked: 2026-12-28 | shelf: 120d | about: vision, accuracy, hallucination, gemini-3.1, opus-4.8 | see: C1
- **What it says:** WildHandBench has 500 real handwritten documents, about two-thirds Chinese and 29% English. The best of 18 models, Gemini 3.1 Pro, scored 71.85% against 77.09% for people reading once without help. Tables were the big gap (60.44 against 74.78). On plain text the best model edged ahead of people, partly because it followed the required format better. Between 63 and 91% of model errors were replacements likelier than the true text, against 49% for people, who tended to leave gaps. The top six were all general models, not specialist text-recognition programs. Claude Opus 4.8 scored 57.70%.
- **Source:** WildHandBench, https://arxiv.org/html/2608.22959. Results and error analysis read.
- **Kind:** measured. Preprint. "Likelier" is judged by another language model, so it is a rough measure.
- **Current?** The latest such test found. No model newer than mid-2026 was included.
- **Find on page:** "humans outperform all models yet the gap is narrow" "the best model actually surpasses humans"

#### D6. Filling a database from handwritten medical forms: the best models got about 85% of set fields right, and all made some answers up
- **Track:** status: current | by: University of the Witwatersrand, Grai Labs and others | from: expert | published: 2026-04 | checked: 2026-12-28 | shelf: 120d | about: vision, medicine, hallucination, accuracy, gpt-5.4, gemini-3.1, sonnet-4.6
- **What it says:** Researchers tried 17 models on four made-up copies of a difficult maternity form mixing dates, tick boxes and handwriting, then ran nine of them on 49 real ones. The best Google and OpenAI models got about 85% of the fields with set choices right. Free text was far worse: on the real forms the lowest word error rate was 0.50, or about one word in two wrong. Every model invented some entries; the lowest rate was about 6%, from GPT-5.4. Giving the model the list of allowed answers for each field was part of the best setup.
- **Source:** Paper on digitising structured handwritten medical forms, https://arxiv.org/html/2604.16504. Abstract, methods and tables read in part.
- **Kind:** measured. Preprint; one form type, 49 real documents. Empty fields count toward accuracy: leaving them out, the overall score of the best model, Gemini 3.1 Pro, falls from 85% to 78%.
- **Current?** Models from spring 2026.
- **Find on page:** "reliability with the lowest hallucination rate (6%)"

#### D7. For old documents, general models already beat specialist software, and choosing a good one matters more than adding a checking loop
- **Track:** status: current | by: Mark Humphries and others; Paul Götz | from: expert | published: 2026-11-20 | checked: 2026-12-28 | shelf: 120d | about: vision, agents, harness, haiku-5.5, gpt-6.1-sol
- **What it says:** In 2024, off-the-shelf models transcribed 18th and 19th century English handwriting with 5.7 to 7% of characters wrong, better than dedicated software, at about a fiftieth of the cost. Having a model correct a first transcript, whether from a model or from the dedicated software, brought errors as low as 1.8%. In November 2026 a study of 120 old printed pages compared one request with an agent that zooms and checks its work. Only 2 of 12 comparisons improved significantly, both where one request had plainly failed. The agent otherwise cost 1.97 to 9.35 times more for no significant gain. The author advises checking a random sample by hand.
- **Source:** Agents in the Archive, https://arxiv.org/abs/2612.11774. Unlocking the Archives, https://arxiv.org/abs/2411.03340. Abstracts only.
- **Kind:** measured. Two preprints; each author tested a tool they had built. The 2024 one covers handwriting, the 2026 one print, so their error rates should not be compared.
- **Current?** The 2026 study tests recent models. The 2024 one uses models long since replaced.
- **Find on page:** "Model choice matters more than workflow" "CERs as low as 1.8%"

#### D8. Text reading works only in scripts a model has seen: even the best failed beyond about thirty
- **Track:** status: current | by: academic researchers | from: expert | published: 2026-04-14 | checked: 2026-12-28 | shelf: 365d | about: vision, bias, hallucination
- **What it says:** GlotOCR Bench shows models text in more than 100 writing systems. Most did well on fewer than ten, and none of the strongest managed more than thirty. On unfamiliar scripts they produced noise, or characters from a similar script they knew. The authors conclude that reading relies on language training as much as on sight.
- **Source:** GlotOCR Bench, https://arxiv.org/abs/2604.12978. Abstract only.
- **Kind:** measured. Preprint; computer-made images of text, not photographs.
- **Current?** From April 2026. Later models were not tested.
- **Find on page:** "fail to generalize beyond thirty scripts"

#### D9. A document tool can invent a whole table and still score 98.6 on a standard accuracy measure
- **Track:** status: current | by: LlamaIndex (Pierre-Loïc Doulcet and others) | from: outside | published: 2026-11-12 | checked: 2026-12-28 | shelf: 365d | about: vision, evals, hallucination, mistral
- **What it says:** On one page, Mistral OCR 4.1 added a table of percentages that was not in the document. A common measure of faithfulness gave it 98.6, the same as a correct result. Measures of overall similarity barely notice one changed digit or added block on a long page. When you test a document tool, count serious errors separately: changed numbers, invented rows, and values under the wrong heading.
- **Source:** ParseBench-2, https://arxiv.org/html/2611.17400, "Revealing severe errors in parser outputs" and related work.
- **Kind:** measured. One example, chosen by a competitor of Mistral. The advice is this library's.
- **Current?** Recent, and a point about measurement more than about one product.
- **Find on page:** "invents a percentage table absent from the document"

### E. Why models misread

#### E1. Pictures that look alike to CLIP also fooled the models built on it
- **Track:** status: partly | by: New York University and Meta (Shengbang Tong and others) | from: expert | published: 2024-01-11 | checked: 2026-12-28 | shelf: 365d | about: vision, embeddings, benchmarks | see: E2
- **What it says:** The authors collected pairs of pictures that differ clearly to a person but that CLIP treats as nearly identical. People answered 95.7% of questions about them correctly. Every model tested except GPT-4V and Gemini scored below the 25% expected from guessing. Adding a second image reader trained without captions raised one model from 5.5 to 16.7 and a stronger one from 24.7 to 28.0. That points to the image reader as one cause, though both stayed far below people.
- **Source:** Eyes Wide Shut?, https://arxiv.org/html/2401.06209. Parts read.
- **Kind:** measured. Academic with Meta; 300 questions.
- **Current?** The mechanism is well supported; the scores are from 2023 models.
- **Find on page:** "human participants accurately answer an average of 95.7%"

#### E2. Often the image reader has the answer and the language model does not use it
- **Track:** status: partly | by: academic researchers (Stephanie Fu and others) | from: expert | published: 2025-06-09 | checked: 2026-12-28 | shelf: 365d | about: vision, architectures, interpretability | see: E1
- **What it says:** On tasks such as judging depth or matching points between pictures, open models did far worse than a simple readout taken straight from their own image reader. The visual information was still available throughout the model. The language part failed to use it and fell back on its habits from text.
- **Source:** Hidden in plain sight: VLMs overlook their visual representations, https://arxiv.org/abs/2506.08008. Abstract read.
- **Kind:** measured. Preprint; open models only, because it needs access to a model's insides.
- **Current?** Not re-tested on 2026 models in anything found.
- **Find on page:** "perform substantially worse than their visual encoders"

#### E3. In 2024 the best models failed at touching circles and crossing lines when shapes were close together
- **Track:** status: partly | by: Auburn University and University of Alberta (Pooyan Rahmanzadehgervi and others) | from: expert | published: 2024-07-09 | checked: 2026-12-28 | shelf: 365d | about: vision, benchmarks, sonnet-3.5 | see: C4
- **What it says:** On seven very simple tasks, four leading models averaged 58.07%, and the best, Claude 3.5 Sonnet, 77.84%. People were expected to get 100%. Models did much better when the shapes were well apart. A test on open models found that the image reader held the information needed for two of the tasks, so again the failure came later.
- **Source:** Vision language models are blind, https://arxiv.org/html/2407.06581v6. Abstract and sections 4 to 6 read in part.
- **Kind:** measured. Academic.
- **Current?** Old models. A September 2026 study ran this test on GPT-6 Astra, Claude Fable 5 and others, but pooled it with other tests and gave no separate score (C1). Similar tests have jumped since (C4, C5), so treat the percentages as history.
- **Find on page:** "58.07% accurate on average"

#### E4. Counting drops sharply past about five objects, much as a quick glance does for people
- **Track:** status: partly | by: Princeton University and others (Declan Campbell and others) | from: expert | published: 2024-10-31 | checked: 2026-12-28 | shelf: 365d | about: vision, interpretability | see: C1
- **What it says:** A model has to keep each object's color, shape and place attached to the right object while all of them share one set of internal features. Models did well with one to five objects and fell sharply from six. People show the same pattern when they are not given time to count one by one. The study suggests one cause for failures at counting and searching. In practice, crop or split a crowded picture, or ask the model to mark each item before counting.
- **Source:** Understanding the Limits of Vision Language Models Through the Lens of the Binding Problem, https://arxiv.org/html/2411.00238. Parts read.
- **Kind:** measured. Academic; artificial scenes; the explanation is a hypothesis. The practical advice is this library's, in line with F4.
- **Current?** Models are from 2024. Newer ones can count step by step or with tools.
- **Find on page:** "dropped sharply for scenes involving 6 or more"

#### E5. What a model knows can override what the picture shows
- **Track:** status: partly | by: academic researchers (An Vo, Anh Totti Nguyen and others) | from: expert | published: 2025-05-29 | checked: 2026-12-28 | shelf: 365d | about: vision, bias, accuracy, gemini-2.5, gpt-4.1, sonnet-3.7
- **What it says:** Five models were shown altered versions of familiar things, such as an Adidas-like logo with a fourth stripe, and asked to count. They averaged 17.05%, though they scored 100% on the originals. Removing the background raised accuracy by 21 points. More thinking helped only up to about 40% accuracy, then hurt. The same risk applies to proofreading: a model tends to report the normal version.
- **Source:** Vision Language Models are Biased, https://arxiv.org/html/2505.23941. Abstract and results read in part.
- **Kind:** measured. Preprint; pictures altered on purpose to trap the model. The last sentence is this library's reading.
- **Current?** The models are from 2025. The study in C1 used this test on 2026 models but gives no separate score. D5 shows the same tendency on real handwriting in 2026.
- **Find on page:** "17.05% accuracy in counting"

#### E6. Models report objects that are not there, especially ones that usually appear together
- **Track:** status: partly | by: Renmin University of China (Yifan Li and others) | from: expert | published: 2023-05-17 | checked: 2026-12-28 | shelf: 365d | about: vision, hallucination, evals | see: C6
- **What it says:** The first systematic study of this found that most models tested invented objects often. The invented ones tended to be common in training material or to go with what really was in the picture. Its test asks plain yes-or-no questions, such as whether there is a chair in the image. You can do the same: ask about things you know are absent and see if the model agrees.
- **Source:** Evaluating Object Hallucination in Large Vision-Language Models, https://arxiv.org/abs/2305.10355. Abstract only.
- **Kind:** measured. Academic, 2023.
- **Current?** The rates are from 2023 models, but this was still the weakest skill on average in July 2026 (C6).
- **Find on page:** "objects that frequently occur in the visual instructions"

#### E7. Models often described pictures that were never attached, without saying so
- **Track:** status: partly | by: Stanford University (Mohammad Asadi, Fei-Fei Li, Euan Ashley and others) | from: expert | published: 2026-03-23 | checked: 2026-12-28 | shelf: 365d | about: vision, hallucination, accuracy, medicine, gpt-5, gemini-3, opus-4.5, sonnet-4.5 | see: E8
- **What it says:** Asked about an image that was not there, GPT-5, Gemini 3 Pro, Claude Opus 4.5, Sonnet 4.5 and related models gave confident visual details more than 60% of the time on average. With instructions of the kind used in testing added, most did so 90 to 100% of the time. Invented medical findings leaned toward disease. A later study of two open models found two causes: guessing from the wording, and forming a false internal picture. Cleaning up the question fixes only the first.
- **Source:** Mirage: The Illusion of Visual Understanding, https://arxiv.org/html/2603.21687. Results and methods read. Mirage Probes, https://arxiv.org/abs/2606.13870. Abstract only.
- **Kind:** measured. Preprints; a model judged which replies admitted the missing image.
- **Current?** Shown on models since replaced. A search on 28 December found no re-test on newer ones.
- **Find on page:** "for images never provided" "spurious images, where it constructs false visual content"

#### E8. Much of a score on popular picture tests could be earned with no picture
- **Track:** status: partly | by: Stanford University (Mohammad Asadi and others) | from: expert | published: 2026-03-23 | checked: 2026-12-28 | shelf: 365d | about: vision, benchmarks, evals, medicine, gpt-5.1, gemini-3, opus-4.5 | see: C8
- **What it says:** On six tests, four leading models kept on average 70 to 80% of their accuracy with the pictures removed. On three of the tests, dropping every question that any of three models got right blind removed about three quarters. On what was left, Gemini 3 Pro fell from 81.0 to 72.8% on MMMU-Pro and from 68.8 to 23.2% on a microscopy test. A small text-only model trained on one chest X-ray test's public questions beat both leading models and radiologists on it. When you test vision, run the same questions with no image.
- **Source:** Mirage: The Illusion of Visual Understanding, https://arxiv.org/html/2603.21687, sections on benchmark scores and cleaning.
- **Kind:** measured. Preprint. Dropping blind-answered questions also drops easy and lucky ones, so the fall overstates the problem somewhat.
- **Current?** The method holds; the figures are for models of early 2026 and before.
- **Find on page:** "retain on average 70" "428 of 1,730 for MMMU-Pro"

#### E9. A model can give the same answer after much of the picture is taken away
- **Track:** status: current | by: Zixuan Lan, Matthew Walter, Jiawei Zhou and others | from: expert | published: 2026-05-21 | checked: 2026-12-28 | shelf: 365d | about: vision, benchmarks, evals, open-weights
- **What it says:** In open models, removing a large share of the image tokens barely lowered scores on a widely used test. Answers depended less on fine detail than accuracy suggested. Support for the right answer could weaken inside the model while the answer stayed the same. The authors conclude that current tests cannot reliably show whether a model used the detail in front of it.
- **Source:** Seeing without Looking: Do Vision-Language Benchmarks Really Test Vision?, https://arxiv.org/abs/2605.22903. Abstract only.
- **Kind:** measured. Open models only.
- **Current?** Recent, as a caution about tests. Not shown on closed models.
- **Find on page:** "removing a substantial fraction of image tokens"

#### E10. Having a model draw what it saw exposes misses that ordinary questions do not find
- **Track:** status: current | by: Xinyan Gao and Chengzhi Mao | from: expert | published: 2026-12-06 | checked: 2026-12-28 | shelf: 365d | about: vision, evals, interpretability, gpt-6-astra
- **What it says:** A small model redraws a photo from its own internal version of it. Where the drawing differs from the photo, questions are written about the difference. This found 2.2 to 4.1 times as many failures as questions written from the photo alone. The questions also caught stronger models: GPT-6 Astra failed 11.6% of these yes-or-no items against 2.8% of plain ones. So a low error rate on easy questions can hide gaps.
- **Source:** Drawing What Multimodal Models See Reveals What They Miss, https://arxiv.org/html/2612.09390. Table 1 and benchmark section read.
- **Kind:** measured. Preprint; 100 photos. Questions were chosen to find failures, so the rates are not typical error rates.
- **Current?** December 2026.
- **Find on page:** "more failures than directly generating questions"

### F. Zooming, cropping and running code

#### F1. Google says letting Gemini crop and process images with code adds 5 to 10% on most vision tests
- **Track:** status: disputed | by: Google DeepMind (Rohan Doshi) | from: expert | published: 2026-01-27 | checked: 2026-12-28 | shelf: 120d | about: vision, google, agents, benchmarks, gemini-3 | see: F2, F3
- **What it says:** With code execution turned on, Gemini 3 Flash can write small programs to zoom, rotate, mark up or count, then look at the new picture before answering. Google reports a consistent 5 to 10% gain on most vision tests. The model zoomed without being asked, but rotating a picture or doing visual arithmetic still needed a prompt.
- **Source:** Introducing Agentic Vision in Gemini 3 Flash, https://blog.google/innovation-and-ai/technology/developers-tools/agentic-vision-gemini-3-flash/. Read in full.
- **Kind:** documented. The maker's claim about its own product.
- **Current?** Large gains with tools are also reported by others (C3, C5). What causes them is disputed (F2, F3).
- **Find on page:** "consistent 5-10% quality boost"

#### F2. An audit found that many crop-and-zoom steps do not affect the answer
- **Track:** status: disputed | by: Zhiheng Wang, Chaochao Lu and others | from: expert | published: 2026-10 | checked: 2026-12-28 | shelf: 365d | about: vision, reasoning, agents, evals | see: F1
- **What it says:** Researchers replaced or damaged the pictures that tools returned to six models on five tests of fine detail. In many runs this changed nothing: the model had called the tool without using the result. In others the crops were useful but requested in no sensible order. Where accuracy rose, a minority of cases produced the gain. Zooming also cost many more tokens.
- **Source:** The Illusion of Visual Tool-Use: A Causal Audit of Thinking with Images, https://aclanthology.org/2026.findings-emnlp.728/. Abstract only.
- **Kind:** measured. Peer-reviewed (Findings of EMNLP 2026). The abstract does not name the six models.
- **Current?** Neither side has tested the other's setup.
- **Find on page:** "visual tool-use is not causally effective"

#### F3. In trained open models, zooming mainly makes up for lost resolution
- **Track:** status: disputed | by: Bingyang Wang and others | from: expert | published: 2026-12-08 | checked: 2026-12-28 | shelf: 365d | about: vision, reasoning, rl, open-weights | see: F1
- **What it says:** The authors removed parts of the zooming process one at a time, across thirteen tests. On general tests, trained models were on average at least as accurate without zooming. On large pictures they kept most of the gain just from locating the right area, whatever the crop showed. The benefit grew with the gap between the picture as the model saw it and the detail a crop could supply. Models zoomed whether or not they needed to, mostly on questions they already got right. In practice, send enough resolution first, and expect zoom to matter for large, detailed pictures.
- **Source:** Demystifying Thinking With Images, https://arxiv.org/abs/2612.12272. Abstract and introduction read.
- **Kind:** measured. December preprint; three open training methods. The practical advice is this library's.
- **Current?** Recent. Closed models were not tested.
- **Find on page:** "a learned resolution gap-filling strategy"

#### F4. For GPT-6 Astra, tools raised some vision scores for little extra cost, while more thinking could cost up to 13 times as much
- **Track:** status: current | by: MBZUAI and Apertix (Hanoona Rasheed and others) | from: expert | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: vision, effort, reasoning, pricing, gpt-6-astra
- **What it says:** Tools improved chart and document reading, counting, and locating things in medical images, for 1.04 to 1.20 times the cost. For counting, the model first pointed at each object and then counted the points. More thinking helped with 2D spatial reasoning, 3D detection and outlining objects, but could cost up to 13.22 times the low-effort price, sometimes for small gains. It added least where the model already saw well.
- **Source:** Hard Vision, Easy Vision, https://arxiv.org/html/2609.35718, section on reasoning effort and tools. Read.
- **Kind:** measured. Preprint; one model. Tools and thinking were tried on different tasks and against different starting points, so the two costs are not a head-to-head comparison.
- **Current?** Holds for the model tested. Costs differ for others.
- **Find on page:** "Tool use can yield gains at modest additional cost"

#### F5. For Opus 5 in July, cropping and running code raised chart and CAD scores more cheaply than extra thinking; by December the newest models gained much less from the tools
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-07-24 | checked: 2026-12-28 | shelf: 120d | about: vision, benchmarks, system-cards, effort, opus-5, opus-5.6, sonnet-5.6 | see: C3
- **What it says:** On both tests Opus 5 scored much higher at the same or lower cost with thinking plus tools than with thinking alone. At top effort it went from 29.6% to 83.0% on Chartography's 100 professional charts. On BenchCAD, which asks for code that rebuilds a 3D part from pictures of it, its overlap with the true shape went from 0.366 to 0.821 (1 is perfect). In December Opus 5.6 scored 77.8% on Chartography without tools and 92.0% with them. Sonnet 5.6 went from 78.2% to 89.4%. On BenchCAD 2.1, a different test, Opus 5.6 scored 89.5% and 91.4%, and Sonnet 5.6 64.5% and 82.0%. In that test's "no tools" runs the model could still see pictures of its work and revise up to 60 times.
- **Source:** System Card: Claude Opus 5, https://assets.claude.com/b514064af1408018e64b1ad24e7d5e75850b4ffd.pdf, sections 8.12 to 8.12.2; System Card: Claude Opus 5.6 and Sonnet 5.6, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, sections 8.13.1 and 8.13.2. Those sections read.
- **Kind:** measured. Anthropic testing its own models, averaged over five runs. The July BenchCAD score is on 1,000 of its 17,900 files.
- **Current?** The July cost advice was shown on Opus 5; the December figures are for today's models. Don't compare the two BenchCAD scores. The Chartography runs may have used different graders, which Anthropic says shifts scores slightly. The tools include running code, so this doesn't show that zooming alone helps (F2, F3).
- **Find on page:** "generally a more cost-effective method of scaling"; "Opus 5.6 scored 89.5% without tools and 91.4% with tools"

### G. Video

#### G1. On linked questions about a video, the systems tested are well short of people
- **Track:** status: current | by: Video-MME-v2 team; Google DeepMind | from: expert | published: 2026-04-06 | checked: 2026-12-28 | shelf: 30d | about: video, vision, benchmarks, google, gemini-3, sonnet-5.5
- **What it says:** Video-MME-v2 uses videos averaging 10 minutes and scores linked questions as a group, so a lucky answer earns little. People scored 90.7. In April the best model, Gemini 3 Pro, scored 49.4, and 38.2 without the sound. Thinking helped when subtitles were present and sometimes hurt on pictures alone. Google now reports 64.6 for Gemini Helium, 56.7 for GPT-6.1 Terra and 49.0 for Claude Sonnet 5.5.
- **Source:** Video-MME-v2, https://arxiv.org/html/2604.05015, results. Gemini, https://deepmind.google/models/gemini/, performance table.
- **Kind:** measured. A preprint for the test; the recent scores are Google rating itself and rivals. Models saw different numbers of frames, and whether Google used sound was not checked, so compare loosely with the human score.
- **Current?** Google's page is live and read today. It does not show each company's largest model on this test.
- **Find on page:** "human experts achieve a score of 90.7" "Group score | 64.6% | 64.1% | 56.7% | 49.0%"

#### G2. Gemini by default looks at one frame a second, and newer versions can search a video instead
- **Track:** status: current | by: Google | from: expert | published: live | checked: 2026-12-28 | shelf: 120d | about: video, google, api, tokens
- **What it says:** The basic mode takes one frame per second, which Google says can miss fast motion. An "agentic" mode reads the transcript first and loads only the parts it needs; Google claims up to 88% fewer tokens and about 7% better quality on long video. Gemini Helium chooses between them by length. For fast action in a short clip, use the agentic mode or set a higher frame rate. Each frame gets only 70 tokens by default, so ask for high resolution when text on screen matters.
- **Source:** Video understanding, https://ai.google.dev/gemini-api/docs/video-understanding.md.txt. Media resolution, https://ai.google.dev/gemini-api/docs/media-resolution.md.txt.
- **Kind:** documented. The maker's page; the savings and quality figures are its own.
- **Current?** Live pages read today.
- **Find on page:** "Up to 88% more token-efficient" "Required only when the use case involves reading dense text"

#### G3. Since 11 December GPT-6.3 Astra can choose which moments of a video to inspect, but check which frames it saw
- **Track:** status: current | by: OpenAI | from: expert | published: 2026-12-11 | checked: 2026-12-28 | shelf: 120d | about: video, openai, api, gpt-6.3-astra
- **What it says:** A new API tool lets the model pick parts of an uploaded video, go back for more frames and listen to the sound. It is the only OpenAI model that supports this so far. OpenAI warns that asking for a time range does not show which frames came back. Before trusting a claim about a moment, compare it with the times of the frames returned.
- **Source:** API changelog, https://developers.openai.com/api/docs/changelog.md, 11 December and the video example. Video understanding, https://developers.openai.com/api/docs/guides/tools-video-understanding.md.
- **Kind:** documented. No accuracy figures.
- **Current?** Added 11 December 2026.
- **Find on page:** "choose which parts of a video to inspect" "currently supports video"

#### G4. In Anthropic's tests Claude could mark the steps in laboratory videos and, in one case, find what went wrong
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-21 | checked: 2026-12-28 | shelf: 120d | about: video, vision, science, bio, system-cards, opus-5.6, sonnet-5.6
- **What it says:** On 60 laboratory videos, Opus 5.6 marked the start of 80% of 413 actions within five seconds of a person's label; Sonnet 5.6 managed 73%, and blind guessing 17%. In a second test, models watched a video of a routine procedure alongside an odd result and had to find the cause. Opus 5.6 did so in eight of eight tries, Sonnet 5.6 in six and Opus 5.5 in two. No model managed it without the video.
- **Source:** Claude Opus 5.6 and Sonnet 5.6 system card, https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card, section 2.2.5.3. That section read.
- **Kind:** measured. Anthropic testing its own models. The labels for the 60 videos are public; Anthropic says Opus 5.6 did about as well on a similar private one. The second test used one video, was graded by a model and has no human baseline.
- **Current?** Recent. It was run as a safety test of biology skills. The part read does not say how video was given to Claude.
- **Find on page:** "annotated the start of 80% of 413 actions"

### H. Arguments and practical warnings

#### H1. Gary Marcus argues that many jobs which depend on seeing are probably safe until new techniques arrive
- **Track:** status: disputed | by: Gary Marcus | from: expert | published: 2026-03-29 | checked: 2026-12-28 | shelf: 365d | about: vision, benchmarks, jobs, robots | see: C2, C3, C4
- **What it says:** Reacting to the Stanford study (E7, E8), Marcus wrote that many jobs needing visual understanding, such as architect, film editor and medical illustrator, probably are not at risk until entirely new techniques are developed. He contrasted them with some office jobs, such as entry-level coder, that may be at risk soon. He also said a home robot that cannot understand what it sees is only a demo. He says Anh Totti Nguyen has long made the same point, and names the paper in E3.
- **Source:** The mirage of visual understanding in current frontier models, https://garymarcus.substack.com/p/the-mirage-of-visual-understanding. Read in full.
- **Kind:** opinion. A long-standing critic, writing about one preprint and older models.
- **Current?** Disputed. Scores on clocks, charts and children's puzzles rose sharply in the following months without an announced new technique (C2, C3, C4). Gaps remain on handwriting and video (D5, G1). None of this measures whole jobs.
- **Find on page:** "until entirely new techniques are developed"

#### H2. A bug in how images are encoded can quietly weaken a model's sight in live use
- **Track:** status: history | by: OpenAI | from: expert | published: 2026-09-25 | checked: 2026-12-28 | shelf: never | about: vision, openai, api, evals, gpt-6-sol, gpt-6-luna
- **What it says:** On 25 September OpenAI fixed an image-encoding bug that had weakened image understanding in GPT-6 Sol and Luna, including computer use. It told users who send images to repeat their tests and retry affected work. It had fixed a smaller bug of the same kind in GPT-5.4 earlier. So picture scores from the first days after a release can be wrong through no fault of the model.
- **Source:** API changelog, https://developers.openai.com/api/docs/changelog.md, 25 September.
- **Kind:** documented. The maker's own notice. The last sentence is this library's reading.
- **Current?** A dated event.
- **Find on page:** "Fixed a bug in image encoding that degraded image understanding"

## Not covered

- **Re-tests of the classic failures.** No separate score on the tests in E1, E3, E5, E6 and E7 was found for GPT-6, Gemini 4 or Claude 5.5 and later, so how far those weaknesses persist is unknown. The study in C1 ran two of them (E3, E5) on GPT-6 Astra but reports only pooled results.
- **Independent scores for Claude Opus 5.6 beyond clocks and charts.** Most of what is known comes from Anthropic's system card, including its engineering-drawing results (F5).
- **How accurately Claude marks positions and boxes.** Anthropic publishes the method but no figure in the pages read.
- **English handwriting on the newest models.** The best recent test is two-thirds Chinese, and the English study is from 2024.
- **How the leading closed models are built to see.** Their makers do not say.
- **Medical imaging, satellite pictures and face recognition**, which need their own evidence, and photos sent to phone assistants by blind users.
- **Several findings rest on abstracts only**: A4, A5, D7, D8, E2, E6, E9, F2 and the second source in E7.
