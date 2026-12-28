# Speech, voice and music

How AI turns speech into text, text into speech, holds a live spoken conversation, copies a voice, and makes music and sound; how good it is; and, in outline, the deals and lawsuits over music. Copyright law in general is in "Copyright, licensing and training data"; how musicians and audiences react in "Creative work, media and games"; fraud in a file on misuse that is not written yet; how to use Claude's voice features in "The Claude app - surfaces, models and settings".

## In short

As of 2026-12-28.

- **Clear English speech is close to solved; hard speech is not.** The best services get about 2% of words wrong on one small independent English test (B1). That average hides groups: in a 2026 test of nine open models, Black American speakers had the highest error rate in every one (B4). Leaders sit within about a point of each other, so test on your own recordings (B1, B2).
- **A transcript can contain sentences nobody said.** All seven open models in a 2026 study invented text on real recordings chosen for being hard, sometimes in clips that were otherwise nearly right (B6). In a small Norwegian hospital study, slightly more of an AI note-taker's major errors began in the transcript (19 of 42) than in the written note (14) (B7). Keep the audio and check names, numbers and anything that matters against it, not against the transcript.
- **Live voice changed in 2026.** ChatGPT's voice, and a Google model so far offered only to developers, listen and talk at the same time instead of taking turns. OpenAI's hands hard questions to a bigger text model in the background (C1, C2). This buys natural timing. Google's own test shows a cost: its new model is slower to stop when you cut in than its turn-taking one (C6).
- **Voice agents improved fast but still fail at actions.** In March the best finished about half of a set of simulated customer-service calls with clean audio (C4). On a newer version of the test, not directly comparable, the best two finish about four in five, and well-known rivals about three in four (C5). A test that scores each action, run on older models, found that even the best took the right one 61% of the time (C7). Have an agent read back names and numbers, and check that the action really happened.
- **"It hears my voice" does not mean "it hears my tone".** In a test built to mislead them, audio models mostly followed the words even when the delivery said something else (C8). Those were mostly older models; no such test of the newest voice products was found.
- **Claude's voice mode turns speech into text, uses preset voices only, and does not run Fable** (C10). No independent test of it was found.
- **Don't trust your ear about who is calling.** ElevenLabs says ten seconds of audio is enough for its clones (D2). In a 2024 study people comparing short clips of strangers took a clone for the real person about 80% of the time (D3). Hang up and call back on a number you already know. Detectors and watermarks help but miss things, so a clean result does not prove a voice is real (D6, D7, D8).
- **AI songs are hard to tell from human ones.** In a 2025 test, listeners asked which of two songs was AI did no better than guessing on random pairs, and were right 66% of the time when the two were similar (E5). More than half of new uploads to Deezer were AI-made at the June 2026 peak, but they drew only 1 to 3% of plays, on a service that keeps them out of its recommendations (E6).
- **Music rights are unsettled.** Warner settled with Suno and Udio; Universal settled with Udio but is suing Suno; Sony is suing both (F1). No US ruling on whether this training is fair use was found, and motions in the labels' first case against Suno are due in June 2027 (F4). A Munich court ruled against Suno in July 2026, but that is not final (F5). Anyone using AI music commercially should know the ground may move.

## Where sources disagree

**One speech model, or a voice model in front of a text model?** Neil Zeghidour, whose company sells the second design, says speech models trail text models in reasoning, so the two should be split (C3). OpenAI and Thinking Machines ship that split (C2). Google describes its duplex model as one continuous stream, though it also has a thinking setting. The test that would settle it is the same tasks run on both designs with the same underlying text model.

**Who leads in live voice?** Google said on 16 December that its duplex model was first on the Artificial Analysis index. Two days later OpenAI said GPT-Live-1.2 beat every other model it compared on four of five voice tests. OpenAI chose those tests, and ran some of the rivals' scores itself. On 28 December the independent index still had Google's Gemini Live Duplex 1 first at 91, with Phonic 1.1 and Gemini Live 1 at 90, Phonic 1 at 89 and GPT-Live-1.2 at 88. The page gives no margin of error, so gaps this small should not decide a choice (C5).

**Are voice agents ready for customer calls?** The leaderboard says the best agents finish about four simulated calls in five (C5). AudioAgentBench finds the best model taking the right action 61% of the time (C7). Two things differ: C7 tested older models, and it scores each action rather than the final result. Running C7 on the December models would show how much is real progress.

**Did newer transcription close the racial gap?** The 2020 study found error rates nearly twice as high for Black speakers (B3). In a 2026 test error rates are far lower, yet the most accurate open model still made about three times as many errors for Black speakers (B4). The two cannot be set side by side: the first used interviews and the second read sentences, which are easier. So a gap clearly remains, but whether it has grown or shrunk is not known. Which measure matters more depends on use: absolute errors for reading a transcript, relative gaps for judging fairness.

**Can people hear that music is AI?** Deezer's survey says 97% cannot (E4). A controlled study found accuracy between 53% and 66% depending on how alike the songs were (E5). Deezer appears to count people who failed to get all three songs right, which is much harder than choosing between two. E5 is the better guide to how well people do on one choice.

**Does training on an AI model's own output clean up its data?** Suno says its v6 used licensed music, users' creations and preference signals. Universal and Sony say those creations came from models trained on their recordings, so the problem carries over (F3). A US court has not decided.

## Findings

### A. How machines learned to hear, speak and play

#### A1. A 2006 method let networks learn speech-to-text without marking where each sound falls
- **Track:** status: history | by: IDSIA (Alex Graves and others) | from: expert | published: 2006 | checked: 2026-12-28 | shelf: never | about: speech, machine-learning, history
- **What it says:** Earlier training needed audio cut up in advance so each slice had a label. Connectionist temporal classification (CTC) lets the network output a letter or a "blank" at every moment, then removes blanks and repeats. Training adds up every timing that gives the right text, so only the audio and its transcript are needed. CTC systems are still used where speed matters more than the last bit of accuracy (B2).
- **Source:** Connectionist Temporal Classification, https://www.cs.toronto.edu/~graves/icml_2006.pdf, introduction and section 3. Read in part.
- **Kind:** measured. The method's authors.
- **Current?** A historical paper; the technique survives.
- **Find on page:** "they require pre-segmented training data"

#### A2. WaveNet (2016) made speech one audio sample at a time and halved the gap to a real voice
- **Track:** status: history | by: Google DeepMind (Aaron van den Oord and others) | from: expert | published: 2016-09-12 | checked: 2026-12-28 | shelf: never | about: speech, neural-networks, history, google
- **What it says:** WaveNet predicts each tiny slice of sound from the ones before it. On a 1 to 5 scale listeners gave it 4.21 in US English, against 4.55 for real recordings, cutting the distance between the best earlier system and natural speech by more than half. This was for short test sentences.
- **Source:** WaveNet: A Generative Model for Raw Audio, https://arxiv.org/pdf/1609.03499, Table 1. Read in part.
- **Kind:** measured. DeepMind testing its own model; preprint.
- **Current?** Overtaken; kept as the turning point for neural speech.
- **Find on page:** "between natural speech and best previous model by more than 50%"

#### A3. Learning from unlabeled audio cut the need for transcripts to minutes
- **Track:** status: history | by: Facebook AI (Alexei Baevski and others) | from: expert | published: 2020-06-20 | checked: 2026-12-28 | shelf: never | about: speech, pretraining, data, meta
- **What it says:** wav2vec 2.0 hides stretches of audio and learns to pick the true one from decoys, using no text. After 53,000 hours of that, 10 minutes of transcripts were enough to reach 4.8% word errors on clean audiobook speech and 8.2% on the harder set. Audiobooks are far easier than conversation. The same idea later made it practical to cover languages with little data (B8).
- **Source:** wav2vec 2.0, https://arxiv.org/pdf/2006.11477, abstract and sections 3 to 5. Read in part.
- **Kind:** measured. The authors' own model on a public test.
- **Current?** A historical result; the approach remains standard.
- **Find on page:** "on 53k hours of unlabeled data still achieves 4.8/8.2 WER"

#### A4. Whisper's lesson: 680,000 hours of loosely labeled web audio bought sturdiness that a single benchmark did not show
- **Track:** status: partly | by: OpenAI (Alec Radford and others) | from: expert | published: 2022-12-06 | checked: 2026-12-28 | shelf: 365d | about: speech, data, openai, open-weights | see: B1
- **What it says:** Whisper was trained on audio paired with whatever transcripts the internet had. Against a model that matched it on the LibriSpeech audiobook test, it made on average 55.2% fewer errors on other speech. On 25 recordings the best paid transcription service, which was computer-assisted, beat it by only 1.15 points. The authors also reported repeat loops and invented passages (B5).
- **Source:** Robust Speech Recognition via Large-Scale Weak Supervision, https://arxiv.org/pdf/2212.04356, sections 3.3, 3.9 and 4. Read in part.
- **Kind:** measured. OpenAI testing its own model; the human comparison is small.
- **Current?** The lesson holds. The model is no longer among the most accurate (B1).
- **Find on page:** "makes 55.2% less errors on average"

#### A5. Turning sound into a short stream of codes is what lets language-model methods work on audio
- **Track:** status: current | by: Google (Neil Zeghidour and others) | from: expert | published: 2021-07-07 | checked: 2026-12-28 | shelf: never | about: speech, music, tokens, google
- **What it says:** A neural codec squeezes a waveform into entries from learned codebooks and rebuilds the sound from them. SoundStream at 3 kbps beat the standard Opus codec at 12 kbps in listening tests. Three seconds of speech is about 72,000 raw samples but only a few dozen codes, few enough for a model to predict like words. A6 and C1 build on this.
- **Source:** SoundStream: An End-to-End Neural Audio Codec, https://arxiv.org/abs/2107.03312. Abstract only; Your Voice Agent is Just a Walkie Talkie, https://ai.engineer/talks/a8EcVumh71E-your-voice-agent-is-just-walkie-talkie (for the 72,000 samples). Written version read.
- **Kind:** measured. Google testing its own codec.
- **Current?** The method is still the basis of many speech models.
- **Find on page:** "SoundStream at 3 kbps outperforms Opus at"

#### A6. In 2023 VALL-E copied an unseen voice from 3 seconds of audio
- **Track:** status: history | by: Microsoft (Chengyi Wang and others) | from: expert | published: 2023-01-05 | checked: 2026-12-28 | shelf: never | about: speech, tokens, deepfakes, microsoft
- **What it says:** Trained on 60,000 hours of English to continue a stream of sound codes, VALL-E took a 3-second clip as its prompt and spoke new text in that voice. Listeners rated the likeness 4.38 out of 5, against 3.45 for the best earlier system of this kind. The authors warned of impersonation.
- **Source:** Neural Codec Language Models are Zero-Shot Text to Speech Synthesizers, https://arxiv.org/pdf/2301.02111, abstract and Table 3. Read in part.
- **Kind:** measured. Microsoft testing its own model; preprint; small listening test.
- **Current?** Copying from a short sample is now a paid feature (D2).
- **Find on page:** "with only a 3-second enrolled"

#### A7. Diffusion made whole songs possible by generating the full length at once
- **Track:** status: history | by: Stability AI (Zach Evans and others) | from: expert | published: 2024-04-16 | checked: 2026-12-28 | shelf: never | about: music, diffusion, history
- **What it says:** Diffusion starts from noise and cleans it up step by step, the method behind many image generators. Earlier music models mostly trained on clips of 10 to 30 seconds, so longer pieces had no overall shape. This model worked on a heavily compressed version of the sound and produced up to 4 minutes 45 seconds in one go, with a structure listeners judged coherent. Newer systems add a planning step first (E1, E2).
- **Source:** Long-form music generation with latent diffusion, https://arxiv.org/html/2404.10301, abstract and introduction. Read in part.
- **Kind:** measured. The makers' own tests; preprint.
- **Current?** Overtaken in quality; diffusion is still used (E2, E3).
- **Find on page:** "long-form music of up to 4m 45s"

### B. Turning speech into text

#### B1. The best transcribers get about 2% of words wrong on one independent English test, too close together to rank with confidence
- **Track:** status: current | by: Artificial Analysis | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: speech, leaderboards, model-choice, benchmarks
- **What it says:** Word error rate counts wrong, missing and added words. On 28 December ByteDance's Seed ASR 2.5 led at 1.59%, then Alibaba's Fun-Realtime-ASR at 1.67%, ElevenLabs Scribe v3 at 1.87% and Microsoft's MAI-Transcribe-2.5 at 1.88%. The test is about 8 hours of English: half the score comes from the company's own voice-agent clips, the rest from European Parliament speeches and earnings calls, with "um" and "uh" removed first. Whisper large-v3 scored anywhere from 3.93% to 9.92% depending on the host, so the provider matters as well as the model. The fastest and cheapest options are other products. Test on your own recordings.
- **Source:** Speech to Text leaderboard, https://artificialanalysis.ai/speech-to-text/non-streaming. Summary, FAQ and provider table read; Speech to Text methodology, https://artificialanalysis.ai/methodology/speech-to-text, dataset sections.
- **Kind:** measured. Third party. The last sentence is this file's advice.
- **Current?** Live leaderboard as read on 28 December 2026.
- **Find on page:** "Seed ASR 2.5 leads with the lowest AA-WER", "~8 hours of audio across AA-AgentTalk"

#### B2. Public transcription tests can be gamed, so the main open leaderboard added hidden ones in May 2026
- **Track:** status: current | by: Hugging Face (Eric Bezzam and others), with Appen and DataoceanAI | from: expert | published: 2026-05-06 | checked: 2026-12-28 | shelf: 365d | about: speech, benchmarks, leaderboards, evals
- **What it says:** Makers can train on public test sets or on audio that resembles them. The Open ASR Leaderboard added private English sets, read and conversational, in several accents. The default ranking still uses public data only; a switch adds the private sets and shows how ranks move. The team says no model is best at everything: accents, conversation, languages and speed favor different ones. The two data suppliers also sell training data, which the team treats as a risk. Its earlier paper found transformer decoders most accurate on average and CTC-type decoders much faster.
- **Source:** Adding Benchmaxxer Repellant to the Open ASR Leaderboard, https://huggingface.co/blog/open-asr-leaderboard-private-data. Read in full; Open ASR Leaderboard paper, https://arxiv.org/html/2510.06961. Abstract only.
- **Kind:** documented. The maintainers on their own method.
- **Current?** In force. The leaderboard page gives no readable table, so ranks are not recorded here.
- **Find on page:** "models improve leaderboard performance without corresponding gains", "achieve the best average WER"

#### B3. In 2020 five commercial transcribers made nearly twice as many errors on Black speakers as on white speakers
- **Track:** status: partly | by: Stanford (Allison Koenecke and others) | from: expert | published: 2020-04 | checked: 2026-12-28 | shelf: 365d | about: speech, bias, accuracy | see: B4
- **What it says:** Systems from Amazon, Apple, Google, IBM and Microsoft transcribed interviews with 73 Black and 42 white speakers. Average word error rate was 0.35 against 0.19. The gap was as large when both groups said identical phrases, which points to how the systems handle sounds rather than word choice.
- **Source:** Racial disparities in automated speech recognition (PNAS), https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32205437&resultType=core&format=json. Abstract only; the publisher's page could not be read.
- **Kind:** measured. Independent academic study.
- **Current?** Those systems are gone. Later tests find lower errors and a gap that remains (B4).
- **Find on page:** "0.35 for black speakers compared with 0.19"

#### B4. The gap is still there in 2026: Black speakers had the highest error rate in all nine open models tested
- **Track:** status: current | by: Srishti Ginjala, Eric Fosler-Lussier and others; University of Washington authors (Michael Scott, Alicia Wassink and others) | from: expert | published: 2026-04-23 | checked: 2026-12-28 | shelf: 365d | about: speech, bias, accuracy, open-weights | see: B3
- **What it says:** On recordings of US speakers all reading the same prompts, the most accurate model (Qwen3-ASR 1.7B) got 8.5% of words wrong for Black speakers and 2.8% for white speakers. The gap was statistically clear in eight of nine models. The exception, Whisper large-v3 (10.2% against 9.4%), did worse on Indian accents by inventing extra words. A separate small test of Amazon, Apple, Google and IBM systems found 20% against 15%, with 23% for ChicanX and 21% for Yakama speakers, but it had only four speakers per group reading word lists. Ask vendors for error rates by group, not one average.
- **Source:** Do LLM Decoders Listen Fairly?, https://arxiv.org/html/2604.21276v1, sections 2 and 3. Read in part; A Sociophonetic Analysis of Racial Bias in Commercial ASR Systems, https://arxiv.org/html/2510.22495, results; published at LREC 2026. Read in part.
- **Kind:** measured. The first is a preprint; both use read speech. The last sentence is this file's advice.
- **Current?** Newest tests found. The leading paid services of December 2026 were not in either. The figures cannot be compared with B3, which used interviews rather than read speech.
- **Find on page:** "have the highest WER across all nine models", "mean WER of 20% compared to 15%"

#### B5. In 2023 Whisper invented phrases in about 1.4% of clips, and 38% of the inventions were harmful
- **Track:** status: partly | by: Cornell and others (Allison Koenecke and others) | from: expert | published: 2024-02-12 | checked: 2026-12-28 | shelf: 365d | about: speech, hallucination, bias, openai | see: B6
- **What it says:** Researchers sent 13,140 short clips from people with and without aphasia (a language disorder, often after a stroke) through OpenAI's service. Some outputs added sentences nobody said, including violence and false associations. It happened more for people with aphasia (1.7% against 1.2%) and in clips with long silences. Five other companies' systems invented nothing comparable on the 187 worst clips. After an update in late 2023 only 12 of those 187 still did it.
- **Source:** Careless Whisper: Speech-to-Text Hallucination Harms, https://arxiv.org/html/2402.08021, sections 2 to 4. Read in part.
- **Kind:** measured. Independent; one source of audio. Rivals were tested only on clips chosen because Whisper failed on them, which flatters them.
- **Current?** The rate is for an old version. The problem is not unique to Whisper (B6).
- **Find on page:** "1.4% of transcriptions in our dataset yielded hallucinations"

#### B6. Seven open models all invented text on hard clips from real earnings calls, even where the transcript was nearly right
- **Track:** status: current | by: AGH University of Krakow (Mateusz Barański and others) | from: expert | published: 2026-06 | checked: 2026-12-28 | shelf: 365d | about: speech, hallucination, accuracy, evals, open-weights
- **What it says:** People marked words with no basis in the sound, in output from four Whisper versions and three Nvidia models, picked for their leaderboard scores in June 2025. Between 21% and 44% of clips had an invention, but the clips were picked because the models disagreed on them, so this is not an everyday rate. Many inventions were stock phrases such as "thank you", yet over a quarter changed the meaning badly even in the mildest models. Automatic detectors were weak: on one Whisper model the best existing one had an F1 score of 53.1%, where 100% is perfect, and the authors' improved version 56.1%.
- **Source:** HALAS: A Human-Annotated Dataset of Hallucinations of Modern ASR Systems, https://arxiv.org/html/2606.23048, sections 2 to 4. Read in part.
- **Kind:** measured. Preprint; severity was graded by GPT-4o mini.
- **Current?** Paid services and newer open models were not tested.
- **Find on page:** "all models indeed hallucinate on real data"

#### B7. In a Norwegian hospital, slightly more of an AI note-taker's major errors began in the transcript than in the written note
- **Track:** status: current | by: Sørlandet Hospital and University of Oslo, in NEJM AI; read through Vibe Graveyard | from: outside | published: 2026-12-21 | checked: 2026-12-28 | shelf: 365d | about: speech, medicine, accuracy, hallucination
- **What it says:** Over five weeks clinicians reported an error that could affect diagnosis or treatment on 42 of 355 returned forms (11.8%, 95% interval 8.9 to 15.6). Of these errors 45.2% began in the transcript alone, 33.3% in the drafted note and 14.3% in both: roughly 19, 14 and 6 cases, so the difference is small. None was graded severe. Only 61% of drafts were evaluated. Comparing the note with the transcript cannot catch a mistake in the transcript.
- **Source:** Clinicians reported major errors in 12% of evaluated AI scribe notes, https://vibegraveyard.ai/story/norway-ambient-ai-scribe-major-errors-outpatient-study/. Second-hand, from the abstract; the journal page was not read.
- **Kind:** measured. One hospital, one product, whose maker gave free access.
- **Current?** Published online 14 December 2026. More in "Medicine and health care".
- **Find on page:** "errors more often originated in the speech-to-text transcript"

#### B8. Open models now attempt more than 1,600 languages, though "covered" does not mean "good"
- **Track:** status: current | by: Meta (Omnilingual ASR team) | from: expert | published: 2025-11-12 | checked: 2026-12-28 | shelf: 365d | about: speech, meta, open-weights, data
- **What it says:** Most of the world's 7,000 or so languages have no speech recognition. Meta released open models covering over 1,600, including more than 500 that Meta says had none before, partly from recordings made with paid local partners. For 78% of them the largest model gets under 10% of characters wrong. That leaves about one in five above it. Communities can add a language with a handful of examples.
- **Source:** Omnilingual ASR, https://arxiv.org/abs/2511.09690. Abstract only; Omnilingual ASR announcement, https://ai.meta.com/blog/omnilingual-asr-advancing-automatic-speech-recognition/ (for the 78%). Read in part.
- **Kind:** measured. Meta testing its own models; no outside check was found.
- **Current?** Widest coverage found.
- **Find on page:** "including over 500 never before served by ASR", "below 10 for 78% of those languages"

### C. Live conversation

#### C1. There are three designs for live voice: a chain of models, one model that takes turns, and one that listens while it talks
- **Track:** status: current | by: Kyutai (Alexandre Défossez and others); OpenAI (Justin Uberti, Zahan Malkani) | from: expert | published: 2024-09-17 | checked: 2026-12-28 | shelf: 365d | about: speech, architectures, tokens, openai, open-weights
- **What it says:** A chain (or "cascade") runs transcription, a text model and speech synthesis in a row: flexible, but slower and deaf to tone. A turn-based speech model hears audio directly but needs a small detector to guess when you have finished; guess early and it cuts you off, late and it drags. A full-duplex model processes your audio and its own at once. Kyutai's open Moshi showed this in 2024 with a delay of about 200 ms, near the 230 ms average gap between human speakers its authors cite. It also writes its words as text just before saying them, which keeps it coherent. GPT-Live removes the turn detector in the same way.
- **Source:** Moshi: a speech-text foundation model for real-time dialogue, https://arxiv.org/pdf/2410.00037, abstract and introduction. Read in part; How we built a realtime system for responsive voice AI, https://openai.com/index/continuous-voice-interaction-with-gpt-live. Read in part.
- **Kind:** documented. Builders describing their own systems.
- **Current?** All three designs are in use.
- **Find on page:** "ical latency of 160ms, 200ms in practice", "removes the turn detector from the audio path"

#### C2. In 2026 the big voice products moved to listening and talking at once, often with a second model doing the thinking
- **Track:** status: current | by: OpenAI, Google DeepMind, Thinking Machines Lab | from: expert | published: 2026-07-08 | checked: 2026-12-28 | shelf: 120d | about: speech, agents, gpt-live-1, gpt-live-1.2, gemini-live-1, openai, google, pricing
- **What it says:** Thinking Machines previewed the design in May. OpenAI's GPT-Live began replacing Advanced Voice Mode as ChatGPT's default voice on 8 July (the old mode was retired in December): it decides many times a second whether to speak, wait or use a tool, and passes search and hard reasoning to a larger model while it keeps talking. OpenAI says over 150 million people a week use ChatGPT's voice and dictation. Google released Gemini Live Duplex 1 on 16 December, mainly for English and for developers; the Gemini app got the turn-based Gemini Live 1 instead. GPT-Live-1.2 added live video on 18 December. Developers pay $0.05 a minute for GPT-Live-1's voice layer plus the model behind it, or $0.09 for Duplex 1, silence included, plus thinking tokens. The two prices do not cover the same work.
- **Source:** Introducing GPT-Live, https://openai.com/index/introducing-gpt-live/. Read in full; Introducing GPT-Live-1.2 with full-duplex video, https://openai.com/index/introducing-gpt-live-1-2/. Read in part; GPT-Live-1 in the API, https://openai.com/index/introducing-gpt-live-1-in-the-api (price); Gemini Live 1 and Gemini Live Duplex 1, https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/. Read in part; Interaction Models, https://thinkingmachines.ai/blog/interaction-models/. Read in part; Google bills its full-duplex voice AI $0.09 a minute, https://ppc.land/google-bills-its-full-duplex-voice-ai-0-09-a-minute-silence-included/ (Google price).
- **Kind:** documented. Makers on their own products; the Thinking Machines model was a research preview.
- **Current?** Newest releases on 28 December 2026.
- **Find on page:** "it can listen and speak at the same time", "$0.05 per minute for the front-end voice layer", "Primarily optimized for English"

#### C3. Expert view: talking over each other makes voice natural, not smart, so keep the voice and the thinker separate
- **Track:** status: current | by: Gradium (Neil Zeghidour) | from: expert | published: 2026 | checked: 2026-12-28 | shelf: 365d | about: speech, agents, architectures
- **What it says:** Zeghidour co-founded Gradium and came from Kyutai, which built Moshi. He argues that many speech-to-speech models are still walkie-talkies that treat "mm-hmm" as an interruption, and that they trail text models in reasoning and tool use. He sees two ways forward: scale one model, or put a small duplex model in front of a large text model. He bets on the second for cost and because the thinker can be swapped. The hard part is the voice model knowing when it does not know. He gave no measurement of the gap.
- **Source:** Your Voice Agent is Just a Walkie Talkie (AI Engineer World's Fair 2026), https://ai.engineer/talks/a8EcVumh71E-your-voice-agent-is-just-walkie-talkie. Written version read.
- **Kind:** opinion. His company sells the design he favors.
- **Current?** Shipping products lean his way (C2). His claim predates December's releases (C5).
- **Find on page:** "Speech-to-speech still does not imply full duplex"

#### C4. [Scores overtaken by Dec 2026, see C5] In March 2026 the best voice agents finished about half of simulated service calls, against 85% for a reasoning text model
- **Track:** status: partly | by: Sierra and Princeton (Soham Ray, Karthik Narasimhan and others) | from: expert | published: 2026-03-14 | checked: 2026-12-28 | shelf: 120d | about: speech, agents, evals, benchmarks, customer-service, bias | see: C5
- **What it says:** tau-Voice ran voice models from Google, OpenAI and xAI through 278 retail, airline and telecom tasks, checked against a database. With clean audio they finished 31 to 51%; with noise, accents and interruptions, 26 to 38%. The 85% was GPT-5 with reasoning; the best non-reasoning text model scored 54%, close to the best voice result. That suggests reasoning explains part of the gap, as well as hearing. Getting spoken names and emails right was the main sticking point, agents sometimes claimed changes they had not made, and accents cost xAI's model 38% of its clean-audio score but Google's almost nothing.
- **Source:** tau-Voice: Benchmarking Full-Duplex Voice Agents on Real-World Domains, https://arxiv.org/html/2603.13686, sections 1, 5 and 6. Read in part.
- **Kind:** measured. Preprint led by Sierra, which sells customer-service agents; simulated callers with synthetic voices.
- **Current?** Newer models score far higher on version 2.0 of the test, which is not directly comparable. The kinds of failure are still worth testing for.
- **Find on page:** "voice agents achieve only 31", "Authentication is the dominant bottleneck"

#### C5. On the newer test the two best voice agents finish about four simulated calls in five, but scores moved several points in two weeks
- **Track:** status: current | by: Artificial Analysis, running Sierra's benchmark | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: speech, agents, benchmarks, leaderboards, customer-service, gpt-live-1, gemini-4
- **What it says:** On tau-Voice 2.0 a simulated caller brings 50 English problems each for an airline, a shop and a phone company. On 28 December: Phonic 1.1 82.8%, Phonic 1 79.9%, Gemini 4 Live 75.0%, GPT-Live-1 with GPT-6 Astra behind it 74.5%, Grok Voice 3.0 71.6%. The page showed no score for Gemini Live 1, Duplex 1 or GPT-Live-1.2. Google's copy of the same table on 16 December gave Phonic 1.1 87.1%, Gemini Live 1 86.9%, Duplex 1 84.7%, GPT-Live-1 80.4%, Gemini 4 Live 79.3% and Grok 66.9%, so results seem to have been revised, and small leads mean little. GPT-Live also runs with extra instructions and a different caller setting. A version 3.0 already exists: Sierra's chart, as Google published it, had Gemini Live 1 at 88.0% and Phonic 1.1 at 87.3%. The same page's overall Speech to Speech Index weighs four things equally: spoken reasoning questions, tau-Voice 2.0, which voice people preferred, and tasks completed in those conversations. On 28 December it read Gemini Live Duplex 1 91, Phonic 1.1 and Gemini Live 1 90, Phonic 1 89, GPT-Live-1.2 88. It says a model needs all four results to be scored, yet its table shows no tau-Voice result for three of these five (Duplex 1, Gemini Live 1, GPT-Live-1.2), so that part cannot be checked.
- **Source:** Speech to Speech leaderboard, https://artificialanalysis.ai/speech-to-speech, "Speech to Speech Index", "Agentic Performance" and the summary table; Google bills its full-duplex voice AI $0.09 a minute, https://ppc.land/google-bills-its-full-duplex-voice-ai-0-09-a-minute-silence-included/ (reproduces Google's 16 December table).
- **Kind:** measured. Third party; the caller is simulated with a synthetic voice, in English. The page does not say why scores changed.
- **Current?** Live page as read on 28 December 2026.
- **Find on page:** "Models must have results for all four components"; "Scores are not comparable with", "the lead comes from different places for each model"

#### C6. Listening while talking has a price: the model ignores "uh-huh" better, but is slower to stop when you really interrupt
- **Track:** status: current | by: Google DeepMind (LiveAV-Bench), reported by PPC Land | from: outside | published: 2026-12-19 | checked: 2026-12-28 | shelf: 120d | about: speech, benchmarks, google, video, gemini-live-1
- **What it says:** On Google's own 861 recordings, Gemini Live Duplex 1 kept going through a listener's "uh-huh" with a score of 97.0, against 53.6 for turn-based Gemini Live 1. When the user truly cut in, it scored 64.0 and took a median 1.11 seconds to stop, against 99.7 and 0.24 seconds. It was also slightly more likely to jump in while someone paused to think. Speaking up about something seen on camera was weak for every model (29.3 at best). GPT-Live was not in the comparison.
- **Source:** Google bills its full-duplex voice AI $0.09 a minute, https://ppc.land/google-bills-its-full-duplex-voice-ai-0-09-a-minute-silence-included/, "Where Duplex 1 scores lower". Second-hand; the paper was not found.
- **Kind:** measured. A maker testing its own model on its own test, in English, with synthetic user voices.
- **Current?** Models as of mid-December 2026.
- **Find on page:** "more gradual acoustic yield"

#### C7. Scored action by action, the best of seven older voice systems took the right one 61% of the time, and early mistakes snowballed
- **Track:** status: partly | by: Gardenia Liu, Yi-Hao Peng and others; University of Maryland and others (Aryan Vijay Bhosale, Dinesh Manocha and others) | from: expert | published: 2026-12-02 | checked: 2026-12-28 | shelf: 120d | about: speech, agents, benchmarks, evals | see: C5
- **What it says:** AudioAgentBench played 221 fixed spoken turns to seven live voice systems. The best passed 80.3% of checks overall, too close to the next three to separate. But on turns that needed an action the best system got 61.4%. Averaged over all seven, action accuracy was only 32.3% on a dental booking task with sound-alike names, and in a 30-turn grocery order it fell 40.5 points from the first half to the second. Text-based baselines hit the same trouble, so this is not only a hearing problem. In a separate test of assistants that see and hear, the best completed all three stages of a task 31.7% of the time.
- **Source:** AudioAgentBench, https://arxiv.org/html/2612.04598, sections 1 to 5. Read in part; DuplexWorld-Omni, https://arxiv.org/abs/2612.14354. Abstract only.
- **Kind:** measured. Two December preprints; the first is graded mostly by an AI judge.
- **Current?** AudioAgentBench ran older models (GPT Realtime, Gemini 2.5 and 3.1 Flash Live, Grok Realtime and others), so it cannot be set against C5 to show the newest systems fail.
- **Find on page:** "peaking at 61.4%", "completes all three task stages in only 31.7%"

#### C8. When words and voice disagree, audio models tested so far mostly follow the words
- **Track:** status: partly | by: University of Southern California (Jiacheng Pang and others); Linkai Peng and others | from: expert | published: 2026-05-26 | checked: 2026-12-28 | shelf: 365d | about: speech, accuracy, evals, benchmarks
- **What it says:** VoxParadox has 2,000 clips whose words claim one thing while the voice shows another, such as age, emotion or speed. No model averaged above 31%; people scored about 81%. GPT-4o Audio got 8.6% and gave the answer the words implied 81.55% of the time. Targeted training raised one open model from 17.4% to 65.2%, so much of the information is there but goes unused. A November study found that some tests of "listening" can be answered from the transcript alone. On questions that do need the sound, its 19 open models trailed Gemini 3.1 Pro by 29 to 42 points, so models differ a lot.
- **Source:** Do Audio LLMs Listen or Read?, https://arxiv.org/pdf/2605.27772, sections 3 and 4. Read in part; Beyond the Transcript, https://arxiv.org/abs/2611.11573. Abstract only.
- **Kind:** measured. Preprints; the first uses synthetic clips built to mislead.
- **Current?** Shown mainly on older models such as GPT-4o Audio and Gemini 2.5 Flash. GPT-Live and Gemini Live were not tested.
- **Find on page:** "from 36.55% to 8.60%", "can be answered from the transcript"

#### C9. Live translation is fast now, but translation scores overstate how well it works between people
- **Track:** status: current | by: Claudio Fantinuoli; Google DeepMind | from: expert | published: 2026-06-14 | checked: 2026-12-28 | shelf: 365d | about: speech, accuracy, evals, google
- **What it says:** Google says Gemini 4 Live Translate (2 December) starts speaking in under two seconds, down from over three, in more than 70 languages. Fantinuoli argues that systems which do well on sentence accuracy still fall far short of interpreters in real meetings: they lag, miss what "this proposal" refers to, flatten hints about how firm a statement is, and give no sign when unsure. Use it for getting by, and be careful where a misunderstanding would be costly. Claude's live translation, in beta, carries its own warning to double-check anything important (C10).
- **Source:** Bridging the Usability Gap, https://arxiv.org/html/2606.16009, introduction and section 4. Read in part; Introducing Gemini 4 Live and Gemini 4 Live Translate, https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate. Read in part.
- **Kind:** opinion. An argument from interpreting research, not a new test; the speed figure is Google's own.
- **Current?** No independent 2026 comparison with human interpreters could be opened.
- **Find on page:** "accuracy illusion", "from over three seconds to under two seconds"

#### C10. Claude's voice mode turns your speech into text, uses preset voices, and since December can do tasks while you talk
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-12-17 | checked: 2026-12-28 | shelf: 120d | about: speech, claude-app, claude-code, privacy
- **What it says:** Your speech is converted to text and by default the recording is deleted and the transcript kept. It runs Haiku, Sonnet or Opus, not Fable. On 17 December Anthropic added spoken tasks (paid plans, not Enterprise), live translation in beta, and 50 voice languages, all but English in beta. Voice calls in Claude Code are in beta. The fixed set of voices is meant to prevent cloning. In a noisy room use push-to-talk. Anthropic does not say which speech models it uses.
- **Source:** Talk instead of type with Claude in more apps and languages, https://claude.com/resources/articles/talk-instead-of-type. Read in full; Use voice mode, https://support.claude.com/en/articles/11101966-use-voice-mode. Read in full; Anthropic updates Claude voice mode, https://techcrunch.com/2026/07/23/anthropic-updates-claude-voice-mode-with-more-capable-models/ (undisclosed voice technology).
- **Kind:** documented. The maker on its product; no independent test was found.
- **Current?** Yes. How to use it is in `The Claude app - surfaces, models and settings.md`, A18.
- **Find on page:** "talk in voice mode in 50 languages", "This prevents voice cloning or impersonation"

#### C11. OpenAI's own tests found GPT-Live slightly worse than its old voice mode on emotional reliance
- **Track:** status: current | by: OpenAI | from: expert | published: 2026-07-08 | checked: 2026-12-28 | shelf: 365d | about: speech, openai, gpt-live-1, system-cards, mental-health
- **What it says:** On deliberately hard prompts made from audio users had agreed to share, GPT-Live-1 scored 0.82 on emotional reliance against 0.88 for the old mode (higher is safer), and the mini model 0.92 on sexual content against 0.97. Other categories were generally equal or better. On 4 August OpenAI said the first safety runs had used a setup that did not match the released model; it re-ran them and says no result fell below its launch standard. These scores are not rates of harm in normal use.
- **Source:** GPT-Live System Card, https://deploymentsafety.openai.com/gpt-live, section 3.1 and change log. The tables did not come through as text.
- **Kind:** measured. A company testing its own product.
- **Current?** Covers GPT-Live-1; the card for 1.2 was not read. Studies of voice and dependence are in `Companions, children and mental health.md`, C1.
- **Find on page:** "slight regression on emotional reliance"

### D. Artificial voices: quality, copying and detection

#### D1. The top synthetic voices are close together in blind votes, while prices differ more than tenfold
- **Track:** status: current | by: Artificial Analysis | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: speech, leaderboards, pricing, model-choice
- **What it says:** Listeners pick between two clips and the votes become a chess-style rating. On 28 December Alibaba's Qwen-Audio-3.1-TTS-Plus led at 1367, then Mistral's Voxtral 3.1 (1349), Fish Audio S3 Pro (1346) and ElevenLabs' v4 Turbo and v4 (1345 and 1344), those four tied within the margin. Among the top ten, list prices ran from about $3 to $80 per million characters. ElevenLabs' launch claim in September to rank first no longer holds.
- **Source:** Text to Speech leaderboard, https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice. Top of the table read.
- **Kind:** measured. Third-party votes on which clip sounds better; says little about hard names or hour-long reading.
- **Current?** Live leaderboard as read on 28 December 2026.
- **Find on page:** "Qwen-Audio-3.1-TTS-Plus"

#### D2. ElevenLabs says ten seconds of audio is enough to copy a voice, so the limits are a company's choice
- **Track:** status: current | by: ElevenLabs (Mati Staniszewski, Piotr Dabkowski); Google DeepMind; OpenAI | from: expert | published: 2026-09-28 | checked: 2026-12-28 | shelf: 120d | about: speech, deepfakes, misuse, security
- **What it says:** ElevenLabs says its v4 model copies a voice from 10 seconds of audio and can make it speak more than 90 languages, with stage directions such as [laughs]. Companies set different limits. Google offers voice copying only to its higher-tier developers, with a spoken consent check. The ChatGPT and Claude apps allow preset voices only (C2, C10).
- **Source:** Introducing Eleven v4, https://elevenlabs.io/blog/eleven-v4. Read in full; Introducing Gemini 4 Live, https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate. Read in part; Introducing GPT-Live, https://openai.com/index/introducing-gpt-live/, "Safety designed for voice".
- **Kind:** documented. Makers on their own products; quality claims untested here.
- **Current?** Current products in December 2026.
- **Find on page:** "using just 10 seconds of audio", "backed by verbal consent verification", "not voice impersonation"

#### D3. People comparing short clips took a cloned voice for the real person about 80% of the time
- **Track:** status: current | by: UC Berkeley (Sarah Barrington, Emily Cooper, Hany Farid) | from: expert | published: 2024-10 | checked: 2026-12-28 | shelf: 365d | about: speech, deepfakes, security
- **What it says:** Researchers cloned 220 speakers with ElevenLabs and played clips to 604 listeners. Given a real clip and a clone, listeners said "same person" about 80% of the time; for two real clips of different, similar-sounding people they rarely did (a median of 11%). The speakers were strangers to them, so this does not show how well people know a relative's voice. Asked whether a single clip was real or AI, they were right 61% of the time on clones and 67% on real voices. Clips averaged about five seconds; real or fake was easier to judge in longer ones. To check a caller, hang up and use a number you already have.
- **Source:** People are poorly equipped to detect AI-powered voice clones, https://arxiv.org/html/2410.03791v2, methods and results. Read in part.
- **Kind:** measured. Academic study, preprint version. The last sentence is this file's advice.
- **Current?** Cloning has improved since, so listening is unlikely to have become a better test.
- **Find on page:** "correctly identified a voice as AI generated only about"

#### D4. In 2025 four of six voice-cloning products took no basic step to confirm the speaker had agreed
- **Track:** status: partly | by: Consumer Reports | from: outside | published: 2025-03-10 | checked: 2026-12-28 | shelf: 120d | about: speech, deepfakes, security, misuse
- **What it says:** Consumer Reports examined Descript, ElevenLabs, Lovo, PlayHT, Resemble AI and Speechify. Four failed to take basic steps to stop unauthorized copying. It asked for a technical check of consent and said weak products may already break consumer protection law.
- **Source:** Do These 6 AI Voice Cloning Companies Do Enough to Prevent Misuse?, https://innovation.consumerreports.org/new-report-do-these-6-ai-voice-cloning-companies-do-enough-to-prevent-misuse/. Announcement read, not the full report.
- **Kind:** measured. A consumer group's review.
- **Current?** Products may have changed since; no repeat was found.
- **Find on page:** "four fail to take basic steps"

#### D5. For phone scams, AI's main new danger is cheap scale, not superhuman persuasion
- **Track:** status: current | by: Fred Heiding, Simon Lermen and others | from: expert | published: 2026-07-10 | checked: 2026-12-28 | shelf: 365d | about: speech, misuse, deepfakes
- **What it says:** 4,100 US adults heard or read scam calls made with AI voices or by people. Overall 16.5% said they would or might comply, and up to 36% when the caller posed as a relative in distress. Some AI voices were rated about as persuasive as human ones. The authors estimate that scam calls do not pay at US wages but can when automated.
- **Source:** Evaluating AI Models' Capability to Automate Voice Phishing Attacks, https://arxiv.org/abs/2607.09970. Abstract only.
- **Kind:** measured. What people said they would do, not real calls or losses.
- **Current?** Models are from before late 2026. Fraud in general is in a file on misuse that is not written yet.
- **Find on page:** "Up to 36% of participants would or might comply"

#### D6. Fake-audio detectors that did well in the lab lost about half their score on fakes from real social media
- **Track:** status: current | by: TrueMedia.org and others (Nuria Alina Chandra and others) | from: expert | published: 2025-03-04 | checked: 2026-12-28 | shelf: 365d | about: speech, deepfakes, security, evals
- **What it says:** On 56.5 hours of audio collected in 2024 from social media and detector users, open detectors' score for telling real from fake (AUC) fell 48% from their academic results. Paid tools and retrained models did better, but none of the paid ones reached 90% accuracy.
- **Source:** Deepfake-Eval-2024, https://arxiv.org/html/2503.02857, abstract and results. Read in part.
- **Kind:** measured. Preprint; the authors say their audio labels have limits that may flatter the paid tools.
- **Current?** Fakes and tools of 2024; the gap between lab and life is the lasting point (D7).
- **Find on page:** "48% for audio"

#### D7. Small edits can fool detectors, though a company's own detector for its own voices held up better
- **Track:** status: current | by: Fordham University and IBM Research (Xiang Li, Pin-Yu Chen, Wenqi Wei); Robin Singh and others | from: expert | published: 2025-03 | checked: 2026-12-28 | shelf: 365d | about: speech, deepfakes, security
- **What it says:** Ten detectors faced 18 kinds of change to the audio. Most coped with noise but not with edits or compression: changing the pitch or speed hurt most of them. Echo hurt few, but a tenth-of-a-second echo took one to 0.558 accuracy, near a coin toss. ElevenLabs' tool for spotting its own voices was strong overall, failing mostly when the sound was badly degraded, except that stretching the clip in time fooled it at every level. A January 2026 study found that detectors that work on one kind of voice generator can fail on another, while combining several approaches held up on the three it tried. A detector for one known maker is a narrower, easier job than spotting any fake.
- **Source:** Measuring the Robustness of Audio Deepfake Detection under Real-World Corruption, https://arxiv.org/html/2503.17577v2, sections 4.2 to 4.4. Read in part; Audio Deepfake Detection in the Age of Advanced Text-to-Speech models, https://arxiv.org/abs/2601.20510. Abstract only.
- **Kind:** measured. Research detectors on set changes; the ElevenLabs test used 10 clips per setting.
- **Current?** Nothing newer that overturns it was found.
- **Find on page:** "Accuracy dropping to 0.558", "may fail against others"

#### D8. Hidden watermarks are spreading, but a missing one proves nothing
- **Track:** status: current | by: AudioMarkBench authors (Hongbin Liu, Neil Gong and others); OpenAI; Google | from: expert | published: 2024-06-11 | checked: 2026-12-28 | shelf: 365d | about: speech, music, deepfakes, security, openai, google
- **What it says:** A watermark hides a signal in generated sound that software can find later. Since 31 July 2026 supported GPT-Live audio carries Google's SynthID mark, and Google marks every track from its Lyria 4 music model. A 2024 academic test of three leading methods of that time found them vulnerable to attempts to remove or forge the mark; how badly depends on what the attacker knows, which the abstract does not break down. No outside test of SynthID on sound was checked for this file. Audio from tools that add no mark will show none.
- **Source:** AudioMarkBench, https://arxiv.org/abs/2406.06979. Abstract only; Introducing GPT-Live (July update), https://openai.com/index/introducing-gpt-live/; Lyria 4, https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/.
- **Kind:** measured. Academic benchmark for the attacks; the makers for their own use.
- **Current?** The attack results are for 2024 methods only.
- **Find on page:** "highlight the vulnerabilities of current watermarking techniques", "now includes SynthID watermarking"

#### D9. A brain implant let a man who had lost his speech talk through a computer in real time
- **Track:** status: current | by: UC Davis (Maitreyee Wairagkar, Sergey Stavisky and others) | from: expert | published: 2025-06-11 | checked: 2026-12-28 | shelf: 365d | about: speech, medicine, science
- **What it says:** Electrodes in the speech area of the brain fed a system that produced sound about a fortieth of a second later, instead of first writing text. The man, who has ALS, could ask questions with his intonation, interrupt, say new words and sing simple tunes. Listeners understood almost 60% of the words, against 4% without it.
- **Source:** First-of-its-kind technology helps man with ALS speak in real time, https://health.ucdavis.edu/news/headlines/first-of-its-kind-technology-helps-man-with-ALS-speak-in-real-time/2025/06. Read in full; the Nature paper was not.
- **Kind:** measured. The university's own account; one patient.
- **Current?** Experimental. Later work was not searched for.
- **Find on page:** "almost 60% of the synthesized words"

#### D10. Voice gives attackers another way to talk a model past its rules
- **Track:** status: partly | by: Speechmatics, MATS, Anthropic and others (John Hughes and others) | from: expert | published: 2024-12-04 | checked: 2026-12-28 | shelf: 365d | about: speech, jailbreaks, security
- **What it says:** An attacker repeats a harmful spoken request with random changes of speed, pitch and noise until one gets through. With 7,200 tries this worked for 59% of requests on Gemini 1.5 Pro, 71% on Gemini 1.5 Flash and on GPT-4o's live voice, and 87% on an open model. Test a voice product by voice, not only in text.
- **Source:** Best-of-N Jailbreaking, https://arxiv.org/html/2412.03556, audio results. Read in part.
- **Kind:** measured. Preprint; some authors were at Anthropic. The last sentence is this file's advice.
- **Current?** Those models are superseded and no repeat on newer voice models was found. Other attacks are in "Prompt injection, jailbreaks and poisoned data".
- **Find on page:** "71% and 87% for Gemini Pro, Flash, GPT-4o Realtime"

### E. Making music and sound

#### E1. In late 2026 music tools moved from "type a prompt, get a song" to editing one part and keeping the rest
- **Track:** status: current | by: Google DeepMind (Lyria team); Suno (Mikey Shulman) | from: expert | published: 2026-12-15 | checked: 2026-12-28 | shelf: 120d | about: music, google, creative
- **What it says:** Google's Lyria 4 (15 December) writes a timed plan of the song first, then lets you rewrite a section, swap an instrument or build around your own hum or loop, for tracks up to five minutes. Suno's v6 (9 September) takes requests such as "change the chorus" and can alter a single word of a lyric. Google lists as still weak: tiny changes in a dense mix, fine mixing, complex time signatures and pronunciation in some languages.
- **Source:** Lyria 4: Evolving music generation into co-production, https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/. Read in full; Introducing v6, https://suno.com/blog/introducing-v6. Read in full.
- **Kind:** documented. Makers' announcements; no independent comparison of the two was found.
- **Current?** Suno released v6.1 on 14 December, not read.
- **Find on page:** "change a single section or instrument", "Update a single lyric without rebuilding the entire song"

#### E2. An open music model now runs on a home graphics card and was rated between two Suno versions
- **Track:** status: current | by: ACE Studio and StepFun (Junmin Gong and others) | from: expert | published: 2026-02 | checked: 2026-12-28 | shelf: 365d | about: music, open-weights, diffusion, chinese-labs
- **What it says:** ACE-Step 1.5 uses a language model to plan the song and a diffusion model to make the sound. The makers say it needs under 4 GB of graphics memory and makes a full song in under 10 seconds on a 2020-era gaming card. In blind votes it landed between Suno v4.5 and v5. Suno kept an edge in matching the requested style and lyrics. Once weights are public, limits built into a company's app no longer apply.
- **Source:** ACE-Step 1.5: Pushing the Boundaries of Open-Source Music Generation, https://arxiv.org/html/2602.00744, abstract and section 5. Read in part.
- **Kind:** measured. The makers' own report; the listening test was run by StepFun, a partner. The last sentence is this file's.
- **Current?** Suno has since moved to v6 (E1).
- **Find on page:** "ranks between Suno-v4.5 and Suno-v5"

#### E3. Sound effects have their own models, and automatic scores for them are still shaky
- **Track:** status: current | by: Sony AI | from: expert | published: 2026-04-02 | checked: 2026-12-28 | shelf: 365d | about: music, video, diffusion, open-weights
- **What it says:** Woosh makes sound effects from a text description or to match a silent video. Its public weights are for non-commercial use; a private version was also trained on licensed effects libraries. It beat a comparable open model on sound quality. The rival scored better on timing, better even than the real videos, which led the authors to warn that the timing measure does not always match what people perceive. Listen before trusting a score.
- **Source:** Woosh: A Sound Effects Foundation Model, https://arxiv.org/html/2604.01929v3, sections 1, 5 and results. Read in part.
- **Kind:** measured. Sony testing its own model.
- **Current?** Paid sound-effect tools were not compared.
- **Find on page:** "MMAudio achieves the lowest DeSync scores"

#### E4. In a 2025 survey 97% of people failed a three-song test of spotting AI music
- **Track:** status: disputed | by: Deezer and Ipsos | from: outside | published: 2025-11-12 | checked: 2026-12-28 | shelf: 365d | about: music, public-opinion, creative-work | see: E5
- **What it says:** Ipsos asked 9,000 adults in eight countries to say which of three tracks were fully AI-made; two were. 97% failed. The release does not say how a partly right answer was counted, or how often people were right on each song. So the figure does not mean people are wrong 97% of the time. In the same survey 80% wanted fully AI music labeled.
- **Source:** Deezer/Ipsos survey, https://newsroom-deezer.com/2025/11/deezer-ipsos-survey-ai-music/. Read in part.
- **Kind:** measured. Paid for by a streaming service that sells AI-music detection.
- **Current?** Often quoted; E5 is the more careful test.
- **Find on page:** "97% of the respondents failed"

#### E5. In a controlled test listeners were at chance on random pairs of songs and right 66% of the time on similar ones
- **Track:** status: current | by: Federal University of Minas Gerais (Flavio Figueiredo and others) | from: expert | published: 2025-09-29 | checked: 2026-12-28 | shelf: 365d | about: music, public-opinion, evals | see: E4
- **What it says:** Each listener heard pairs with one AI song and one human song. On random pairs they picked the AI song 53% of the time, no better than guessing. When the two were alike in style it was 66%, and 75% if the songs also had lyrics. People with more than five years of playing music did better, and older listeners did worse. Those who got it right more often mentioned the voice, the sound or technical details. The AI songs were ones Suno users had shared on Reddit up to February 2025.
- **Source:** Echoes of Humanity: Exploring the Perceived Humanness of AI Music, https://arxiv.org/html/2509.25601v1, methods and results; NeurIPS 2025 Creative AI track. Read in part.
- **Kind:** measured. Academic; 308 listeners kept out of 653 who started, 73% of them Portuguese speakers.
- **Current?** The AI songs are from early 2025 or before; newer ones may be harder to spot, but no repeat was found.
- **Find on page:** "is not significantly different from"

#### E6. AI tracks passed half of new uploads to Deezer at the June 2026 peak, yet drew 1 to 3% of plays
- **Track:** status: current | by: Deezer | from: outside | published: 2026-07-21 | checked: 2026-12-28 | shelf: 120d | about: music, creative-work, misinformation
- **What it says:** About 90,000 fully AI-made tracks arrived each day in June, more than half of all uploads on peak days. Deezer keeps them out of its recommendations, which it says explains much of the low listening. It judged up to 85% of the plays they got in 2025 to be fraudulent, against 8% across the whole service, and now removes AI tracks used for fraud or unplayed for six months. It claims its detector is 99.8% accurate and wrongly flags fewer than 1 in 10,000 human tracks; no outside check was found.
- **Source:** Deezer: AI music has surpassed 50% of new music uploads for the first time, https://newsroom-deezer.com/2026/07/ai-music-exceeds-50-percent-daily-uploads-deezer/. Read in part.
- **Kind:** measured. One service's own data and detector, which it sells.
- **Current?** Newest Deezer figures found. Other services were not checked.
- **Find on page:** "between 1 and 3% of total streams", "up to 85% of the streams generated"

### F. Music rights, in outline

#### F1. The three big labels have split: Warner has settled, Universal does both, and Sony is suing both main AI music firms
- **Track:** status: current | by: Music Business Worldwide; Warner Music Group; ElevenLabs | from: outside | published: 2026-12-23 | checked: 2026-12-28 | shelf: 120d | about: music, copyright, law, business
- **What it says:** Universal settled with Udio in October 2025, and Warner with both Udio and Suno in November 2025. Udio has also signed Merlin, Kobalt and the US music publishers' association. Sony is the only major still fighting Udio and filed a second suit in July 2026 over 30,117 recordings. Universal and Sony are both suing Suno (F3, F4). Universal has meanwhile licensed Spotify (fan covers and remixes, May), ElevenLabs (a remix platform in development, September) and TYGER (game music, October). Terms are not public.
- **Source:** US musicians' union moves to expand AI lawsuit, https://www.musicbusinessworldwide.com/us-musicians-union-moves-to-expand-ai-lawsuit-against-universal-and-warner-citing-universals-spotify-and-tyger-deals/. Read in full; Suno confirms V6 model was trained on 'creations' from users, https://www.musicbusinessworldwide.com/suno-confirms-v6-model-was-trained-on-creations-from-users-as-it-blasts-latest-sony-and-universal-lawsuit (Udio's deals and Sony's second suit). Read in full; Judge denies Sony Music bid to add over 30,000 recordings, https://www.musicbusinessworldwide.com/sony-music-denied-bid-to-add-30k-recordings-to-its-udio-lawsuit/. Read in part; Universal Music Group and ElevenLabs agreement, https://elevenlabs.io/blog/umg. Read in full.
- **Kind:** reported. Trade press and the companies' own releases.
- **Current?** Sony's position as of September 2026; no later change was found.
- **Find on page:** "Universal settled its copyright lawsuit against Udio", "leaving Sony as the only major without one"

#### F2. Warner's deal traded its lawsuit for licensed models, artists' consent and limits on downloads
- **Track:** status: current | by: Warner Music Group and Suno | from: outside | published: 2025-11-25 | checked: 2026-12-28 | shelf: 120d | about: music, copyright, business
- **What it says:** Suno agreed to replace its models with licensed ones in 2026, to allow downloads only on paid plans with monthly caps, and to use artists' names, voices, likenesses or compositions in new AI songs only if they opt in. Suno launched v6 with Warner, BMG and Believe on 9 September 2026 and said it would retire older models. If you rely on Suno, check what your plan lets you download.
- **Source:** Warner Music Group and Suno forge groundbreaking partnership, https://www.wmg.com/news/warner-music-group-and-suno-forge-groundbreaking-partnership. Read in full; Introducing v6, https://suno.com/blog/introducing-v6. Read in full.
- **Kind:** documented. The parties' announcements.
- **Current?** In force; today's plan limits were not checked.
- **Find on page:** "The deal also settles previous litigation", "we will retire our previous models"

#### F3. Universal and Sony say Suno's new "licensed" model inherited the old infringement
- **Track:** status: current | by: Universal Music Group, Sony Music; reported by Music Business Worldwide | from: outside | published: 2026-09-22 | checked: 2026-12-28 | shelf: 120d | about: music, copyright, law, distillation, data
- **What it says:** Suno says v6 was trained on partners' licensed music, users' creations and preference signals, and its team's learnings. The labels' suit of 18 September covers 60,202 recordings. It argues that users' creations came from models trained on those recordings, so training on them "launders" the infringement, and that v6 may have been taught by the older models. These are claims, not findings. If a court agrees, retraining on a model's own output would not be a clean start for any AI company.
- **Source:** Suno confirms V6 model was trained on 'creations' from users, https://www.musicbusinessworldwide.com/suno-confirms-v6-model-was-trained-on-creations-from-users-as-it-blasts-latest-sony-and-universal-lawsuit. Read in full.
- **Kind:** reported. Trade press quoting the complaint and Suno. The last sentence is this file's.
- **Current?** Still before the court; no ruling was found on 28 December 2026.
- **Find on page:** "it launders it", "interactions including creations and preference signals"

#### F4. No US ruling yet on whether training a music model is fair use; motions in the first Suno case are due in June 2027
- **Track:** status: current | by: Music Business Worldwide (Mandy Dalugdug) | from: outside | published: 2026-11-17 | checked: 2026-12-28 | shelf: 120d | about: music, copyright, law
- **What it says:** Fair use is the US rule that allows some copying without permission. The labels' first suit against Suno, from June 2024, covers 560 recordings. Suno asked to freeze the second suit until the judge rules on fair use in the first; the labels say that could delay any look at v6 until at least 2028, and offer a partial pause instead. The law allows up to $150,000 per recording for willful copying, a theoretical $9 billion across the second suit. Sony's case against Udio in New York, over 333 recordings, is also expected to turn on fair use and could be decided first.
- **Source:** Universal and Sony fight Suno's bid to freeze second lawsuit, https://www.musicbusinessworldwide.com/universal-and-sony-fight-sunos-bid-to-freeze-second-lawsuit-warning-its-latest-ai-models-could-escape-scrutiny-until-at-least-2028/. Read in full; Judge denies Sony Music bid to add over 30,000 recordings, https://www.musicbusinessworldwide.com/sony-music-denied-bid-to-add-30k-recordings-to-its-udio-lawsuit/ (the Udio case). Read in full.
- **Kind:** reported. Trade press from court filings.
- **Current?** A search on 28 December found no ruling on the freeze, and none on fair use in either case.
- **Find on page:** "Summary judgment motions are due by June 22, 2027", "expected to move for summary judgment"

#### F5. A Munich court held Suno liable in July 2026 for its training, for the model itself and for the songs it produced
- **Track:** status: current | by: Landgericht München I, explained by Reed Smith and CMS | from: outside | published: 2026-07-31 | checked: 2026-12-28 | shelf: 120d | about: music, copyright, law, eu
- **What it says:** The German collecting society GEMA sued over six well-known songs and Suno's v3.5 and v4. The court found the songs were "memorized" in the model, which counts as a copy, and that Suno, not the user, answers for the output. It applied US law to the US training and rejected fair use on these facts. The testers had typed in the original lyrics, the title and a style, in some cases over 100 times; the court still called the prompts simple because they gave no melody. The route to judging conduct in the US is open only to collecting societies.
- **Source:** GEMA notches a second transatlantic AI copyright win in Germany, https://www.reedsmith.com/our-insights/blogs/viewpoints/102nfis/gema-notches-a-second-transatlantic-ai-copyright-win-in-germany/. Read in part; AI music generators: Suno judgment strengthens rights holders' position, https://cms.law/en/deu/legal-updates/ai-music-generators-suno-judgment-strengthens-rights-holders-position. Read in part.
- **Kind:** reported. Two law firms' accounts, not the judgment.
- **Current?** Not final when both accounts were written; a search on 28 December found no report of an appeal. Older Suno models only.
- **Find on page:** "in some instances more than 100 times", "The judgment is not yet final and absolute"

#### F6. Suno and Udio have admitted training on audio taken from YouTube
- **Track:** status: current | by: Music Business Worldwide; 404 Media (Jason Koebler) | from: outside | published: 2026-09-22 | checked: 2026-12-28 | shelf: 365d | about: music, copyright, data
- **What it says:** In a September 2026 court filing Suno admitted that audio "was obtained from YouTube for use as training data" and that it used tens of millions of recordings. Udio made a similar admission in April. Both say this is fair use. Source code taken by a hacker, apparently from 2023 and 2024, lists over 110,000 hours from YouTube Music and smaller sets from Deezer, Genius and stock libraries.
- **Source:** Suno confirms V6 model was trained on 'creations' from users, https://www.musicbusinessworldwide.com/suno-confirms-v6-model-was-trained-on-creations-from-users-as-it-blasts-latest-sony-and-universal-lawsuit. Read in full; Judge denies Sony Music bid to add over 30,000 recordings, https://www.musicbusinessworldwide.com/sony-music-denied-bid-to-add-30k-recordings-to-its-udio-lawsuit/. Read in part; Hack Reveals Suno AI Music Generator Scraped YouTube, Deezer, and Genius, https://www.404media.co/hack-reveals-suno-ai-music-generator-scraped-youtube-deezer-and-genius/. Free portion only.
- **Kind:** reported. Court filings through trade press, plus stolen material seen by one outlet.
- **Current?** Describes models before v6; what v6 learned from is disputed (F3).
- **Find on page:** "audio data was obtained from YouTube", "obtained audio data from YouTube", "decades worth of music"

#### F7. Session musicians say the label deals leave them out, and are suing Universal and Warner
- **Track:** status: current | by: American Federation of Musicians; reported by Music Business Worldwide | from: outside | published: 2026-12-23 | checked: 2026-12-28 | shelf: 120d | about: music, copyright, jobs, creative-work
- **What it says:** The union sued in June 2026, saying the labels licensed recordings its members played on without pay or credit. The labels answer that no agreement sets a rate for AI use and that the union conceded this in court. In December the union asked to add the Spotify and TYGER deals. "Artists opt in" may cover the named artist and not the players.
- **Source:** US musicians' union moves to expand AI lawsuit, https://www.musicbusinessworldwide.com/us-musicians-union-moves-to-expand-ai-lawsuit-against-universal-and-warner-citing-universals-spotify-and-tyger-deals/. Read in full.
- **Kind:** reported. Court letters from both sides.
- **Current?** Undecided on 23 December 2026.
- **Find on page:** "without compensation or credit"

## Not covered

- An independent comparison of music generators, or of paid sound-effect tools. None was found; E1 to E3 rest on the makers.
- An independent test of Claude's voice mode, or any Anthropic research on audio beyond its part in the attack study in D10.
- How AI live translation compares with professional interpreters. Trade bodies report that a World Health Organization trial found one product unfit for important meetings, but neither the WHO report nor their page could be opened.
- Accent and dialect gaps in the leading paid transcription services of late 2026.
- How well tools separate speakers, and the accuracy of live rather than recorded transcription.
- The NO FAKES Act, a US bill on voice and likeness. Search results say it cleared a Senate committee in June 2026; no page on its December status was opened. It belongs in "US AI law, courts and liability".
- Voice actors and dubbing, which belong in "Creative work, media and games", and losses from voice-clone fraud, for which only second-hand figures were found.
- GPT-Live-1.2's safety card, Meta's Muse Realtime Voice and Suno v6.1, which were not read.
