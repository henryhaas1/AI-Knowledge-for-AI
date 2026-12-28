# Image and video generation

How AI makes and edits pictures and video, how to ask for what you want, which tools lead in December 2026, what they still get wrong, what the makers' terms allow, and what happened to Sora. How models read pictures is in "Seeing - images, documents and screens". Models that simulate a world you can act in are in "World models and simulated worlds", and sound on its own is in "Speech, voice and music". Fakes, watermarks and detection are in "Misinformation, deepfakes and elections", artists and studios in "Creative work, media and games", and lawsuits in "Copyright, licensing and training data".

## In short

As of 2026-12-28.

- **This is now ordinary production technology.** In September OpenAI counted more than 3 billion images a week made with its tools (C5). Netflix said in July that about 300 of its titles so far in 2026 had used generative AI somewhere, mostly in post-production (C6). The two top-rated video models make clips of up to 30 and 45 seconds, with matching sound, in one go (D6, D7).
- **Most of these models start from random noise and clean it up in steps,** usually on a compressed version of the picture (A1, A2). Not all do. OpenAI said its 2025 image generator built the picture as part of a language model, and Google's newest is adapted from a Gemini model. Neither company has fully explained its current design (A5).
- **Pick a tool by the job, and check the live board first.** In blind votes on 28 December, OpenAI's GPT Image 2.6 led at making pictures and Microsoft's MAI-Image-2.7 was level with it at editing them. Nano Banana 3 was a little behind, at about a sixth of the price listed for OpenAI's model, which was run at its top quality setting (C1, C2). For video from text with sound, Kling 4.5 Preview and Meta's Muse Video 2 were tied. Muse was listed at a third of the price, but at lower resolution (720p). For bringing a still picture to life, Kling led alone (C3). These votes measure what people like, not whether the picture is correct; tests of correctness are in F2.
- **Two names in older guides are out of date.** OpenAI closed the Sora app in April and its developer service in September (E1). Google's Veo is being replaced by Gemini Omni in the Gemini app, and its preview versions left the Gemini API on 22 October. Google Cloud still lists Veo 3.1 as supported until at least May 2027 (D8, D9).
- **Make few edits in a row, and start again from the original when you can.** On one test graded by software, a leading early-2026 model had every edit right 79% of the time after one edit but only 49% after three. The same paper saw GPT Image 2.5 disturb the background more with each of five edits (F1). Faces also drift with repeated edits (B5). The newest tools promise better, in their makers' words (D1, D3). In an outside test of faces after five edits, Ideogram 4.6 and 4.5 came first and Nano Banana 3 fifth; no result for GPT Image 2.6 was found (F6).
- **To get what you want, describe what would be seen, put exact wording in quotes, say what each attached file is for, and change one thing at a time.** The makers' guides agree on this, though none publishes a test of it (J1, J6, J7). For a picture edit, also say what must stay the same (J9). Describe what should be there, not what shouldn't; short exclusions such as "no logos" or "no music" are accepted by some tools (J2, F7).
- **Having a chatbot write the prompt first can help or hurt.** On an older OpenAI image model that already rewrote prompts, it cut the share of exact requirements met from 69.6% to 47.1% (J3). For 30-second clips, Alibaba's own rewriter, which plans the shots, did far better than the plain request on Alibaba's video model (J5). When details must be exact, try your own wording first. For a longer clip, write a shot list (J10).
- **Check counts, left and right, small text, facts and physics by eye.** Google lists several of these as weak points of its newest image model (D2). In a late-2025 test judged by people, the best model got every detail right on only 36% of combined prompts (F2). Realistic video is not evidence of correct physics: six generators scored about 0.8 for visual quality, but none averaged above 0.42 out of 1 on lawful motion (G4). Whether scale will fix this is argued over (G1, G6, G7).
- **Read the terms before using results in business.** OpenAI, Google, Runway and Ideogram don't claim to own what you make. Luma allows commercial use only under a suitable paid plan. Kling's general terms require written permission, while its terms for paying developers don't (K1). Black Forest Labs, Runway, Luma and Kling may train on what you upload (K2). Models can also reproduce training pictures. How often depends on the model, and no such test of 2026 commercial models was found (H1, H2).
- **Claude cannot make or edit pictures with an image model, and cannot tell if one is AI-made** (I1). It draws by writing code instead, which keeps every part editable. For diagrams, posters and slides that is often the better route; for photorealism, use an image model (I2, I3).

## Where sources disagree

**Are video models learning how the world works?** Google DeepMind researchers say yes, in an early form: Veo 3 did many visual tasks it was never trained for (G6). The CLVG-Bench authors found leading models under 25% on logic-based tasks and near zero on interactive ones (G7). A ByteDance-led study, using small models in a toy world, found they copied the nearest training example and concluded that scale alone will not fix it (G1). Scores on filmed experiments are rising, but the top video entries use specially written prompts and mostly pick the best of several tries (G3). Different tasks and models explain much of the gap. What would settle it: one test on situations unlike the training data, run by outsiders on current models, one try each, with the same prompts.

**Will one-step generation replace step-by-step diffusion?** In February 2026 the authors of "drifting models" reported the best one-step scores so far on a standard test. Sander Dieleman of Google DeepMind doubts the idea will scale, because it needs a good ready-made feature reader to work at all, a limit the authors also report (B3). A one-step text-to-image product matching the leaders in blind votes would answer him.

**Should graphics be painted by an image model or written as code?** Simon Willison prefers code for diagrams, posters and interface parts, because everything stays editable (I3). Ten days after he wrote, Google released an image model that splits pictures into layers and exports editable files (D1). Google's own card still lists small text and partial edits as weak (D2). The one side-by-side test found covers maths diagrams and older models. The best code was somewhat more exact, but it failed to run 11% to 29% of the time (I4). No such test of posters or slides was found.

**Should a language model rewrite your prompt first?** Black Forest Labs, Kling and OpenAI's Responses API build this in (J1, J3), and Alibaba measured large gains for long clips with its own rewriter (J5). Meta says heavy rewriting tends to make its video model's results worse (J13). One study found that it hurt on a tool that already rewrote prompts and helped slightly on one that did not (J3). Older tests found better looks and variety but no closer match to the request (J4). The tool, the length of the clip and the goal explain much of this. A test on current tools, with and without rewriting, would settle more.

**Can you keep editing the same picture?** Google says Nano Banana 3 holds faces and rooms steady over long sessions, and Black Forest Labs suggests sending each result back with one change. Yet Google's own guide also advises staying one or two steps from a good original (J9), and its model card lists characters that don't always match (D2). Tests find damage building up on earlier models (F1). On faces after five edits, models differ widely (F6).

**Why did OpenAI end Sora?** OpenAI spoke of computing demand and a shift to simulation research for robots. The Wall Street Journal, as summarized by TechCrunch, reported falling use and costs of about $1 million a day (E2). The two fit together. OpenAI has not confirmed the figures.

## Findings

### A. How a model makes a picture

#### A1. A diffusion model learns to undo noise, so it can start from pure static and clean it into a picture
- **Track:** status: current | by: Stanford and UC Berkeley (Jascha Sohl-Dickstein and others; Jonathan Ho, Ajay Jain, Pieter Abbeel) | from: expert | published: 2015-03-12 | checked: 2026-12-28 | shelf: never | about: diffusion, images
- **What it says:** In training, real pictures are buried in random noise a little at a time, and a network learns the reverse. To make a new picture, it starts from pure noise and applies the learned clean-up step again and again. The 2015 paper took the idea from statistical physics. In 2020 a simpler recipe made it competitive: show the network a noisy picture and train it to guess the noise that was added.
- **Source:** Deep Unsupervised Learning using Nonequilibrium Thermodynamics, https://arxiv.org/abs/1503.03585; Denoising Diffusion Probabilistic Models, https://arxiv.org/abs/2006.11239. Abstracts, and parts of the second paper.
- **Kind:** documented. The original method papers.
- **Current?** The core idea still holds. What the network is asked to predict has changed since (A4, A6).
- **Find on page:** "slowly destroy structure in a data distribution" ; "high quality image synthesis results using diffusion"

#### A2. Working on a compressed version of the picture is what made large pictures affordable
- **Track:** status: current | by: LMU Munich and Runway (Robin Rombach, Andreas Blattmann and others) | from: expert | published: 2021-12-20 | checked: 2026-12-28 | shelf: 365d | about: diffusion, images, video
- **What it says:** Earlier models cleaned up every pixel, which often took hundreds of GPU days of training. Latent diffusion first squeezes the picture into a small grid of numbers (the "latent"), does the clean-up there, then expands the result back into pixels. The same paper added a way for words or boxes to steer each step. Stable Diffusion came from this work. Google's model card says Veo 3 works this way for both video and sound, and calls it the standard approach.
- **Source:** High-Resolution Image Synthesis with Latent Diffusion Models, https://arxiv.org/abs/2112.10752, abstract only. Veo 3 Model Card, https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-Model-Card.pdf, "Architecture".
- **Kind:** measured, by the authors; documented for Veo.
- **Current?** Still the common design. The compression step is being questioned in research (A6).
- **Find on page:** "often consumes hundreds of GPU days" ; "Veo 3 utilizes latent diffusion"

#### A3. Using a transformer for the clean-up made quality rise steadily with computing power, and Sora applied this to video
- **Track:** status: current | by: UC Berkeley and New York University (William Peebles, Saining Xie); OpenAI | from: expert | published: 2022-12-19 | checked: 2026-12-28 | shelf: 365d | about: diffusion, transformers, scaling, images, video
- **What it says:** The Diffusion Transformer cuts the compressed picture into patches and treats them like the words in a sentence. Across the sizes tested, more computing per step went with better scores. OpenAI's first Sora did the same with small blocks of video that span space and time. OpenAI said its samples improved markedly as training computing grew.
- **Source:** Scalable Diffusion Models with Transformers, https://arxiv.org/abs/2212.09748, abstract only. OpenAI, Video generation models as world simulators (February 2024), https://openai.com/index/video-generation-models-as-world-simulators/.
- **Kind:** measured on one academic picture test; OpenAI describing its own model.
- **Current?** The design outlived Sora: the 2025 and 2026 image research cited here still builds on it (A6).
- **Find on page:** "consistently have lower FID" ; "Sora is a diffusion transformer"

#### A4. Flow matching teaches the model a straighter path from noise to picture, and FLUX 3 is built on it
- **Track:** status: current | by: Meta AI and Weizmann Institute (Yaron Lipman and others); Black Forest Labs | from: expert | published: 2022-10-06 | checked: 2026-12-28 | shelf: 365d | about: diffusion, images, video
- **What it says:** Instead of guessing noise, the network learns which way and how fast each point should move to get from noise to picture. Ordinary diffusion is one special case. Straighter paths trained faster, needed fewer steps and scored better on the authors' tests. Black Forest Labs says every FLUX 3 ability comes from one flow-matching model trained on images, video and sound together.
- **Source:** Flow Matching for Generative Modeling, https://arxiv.org/abs/2210.02747, abstract only. FLUX 3, https://bfl.ai/blog/flux-3 (23 July 2026), "Launch Plan".
- **Kind:** measured, by the authors; documented for FLUX, by its maker.
- **Current?** In use in 2026.
- **Find on page:** "These paths are more efficient than diffusion paths" ; "same underlying multimodal flow matching model"

#### A5. Some leading picture makers are part of a language model, and their makers say little about how the current ones work
- **Track:** status: current | by: OpenAI; Google DeepMind | from: expert | published: 2025-03-25 | checked: 2026-12-28 | shelf: 120d | about: images, architectures, openai, google
- **What it says:** OpenAI wrote that, unlike the older DALL-E, its GPT-4o picture maker was autoregressive: it produces output piece by piece, as a language model writes. It credited this with better instruction following, text in pictures and edits to supplied images. Google's card says Nano Banana 3 is adapted from Gemini 3.6 Flash and gives no method for making the pixels. No official statement was found on how GPT Image 2.5 or 2.6 work. Claims that they are "autoregressive" or "diffusion" are second-hand. Hybrids also exist: one network can write words and clean up pictures ("New architectures and continual learning", E1).
- **Source:** Addendum to GPT-4o System Card, https://cdn.openai.com/11998be9-5319-4302-bfbf-1167e093f1fb/Native_Image_Generation_System_Card.pdf, section 2.1. Nano Banana 3 Model Card, https://deepmind.google/models/model-cards/nano-banana-3/, "Architecture".
- **Kind:** documented. The makers, with little technical detail.
- **Current?** The OpenAI statement is about its 2025 model only.
- **Find on page:** "4o image generation is an autoregressive" ; "Nano Banana 3 is adapted from Gemini 3.6 Flash"

#### A6. Newer research replaces or drops the compression step
- **Track:** status: current | by: New York University (Boyang Zheng, Saining Xie and others); MIT (Tianhong Li, Kaiming He) | from: expert | published: 2025-10-13 | checked: 2026-12-28 | shelf: 365d | about: diffusion, images, architectures
- **What it says:** One team swapped the usual compressor for a network already trained to understand pictures, which learned faster and scored very well. Another removed the compressor. Its plain transformer works on large blocks of pixels and predicts the clean picture directly, where predicting noise can fail badly.
- **Source:** Diffusion Transformers with Representation Autoencoders, https://arxiv.org/abs/2510.11690; Back to Basics: Let Denoising Generative Models Denoise, https://arxiv.org/abs/2511.13720. Abstracts only.
- **Kind:** measured, by the authors, on labelled ImageNet pictures rather than text prompts.
- **Current?** Nothing found shows whether commercial models use either idea.
- **Find on page:** "replacing the VAE with pretrained representation encoders" ; "no tokenizer, no pre-training, and no extra loss"

### B. Speed and control

#### B1. The "follow my prompt harder" setting costs variety
- **Track:** status: current | by: Google Research (Jonathan Ho, Tim Salimans) | from: expert | published: 2022-07-26 | checked: 2026-12-28 | shelf: 365d | about: diffusion, images, video
- **What it says:** With classifier-free guidance, the model makes two predictions at each step, one with the prompt and one without, then pushes further in the direction the prompt adds. A small push gave the most realistic overall mix. A strong push gave sharper, more recognizable pictures with less variety. Running the model twice per step also costs time. If results look samey or overcooked, lower this setting where the tool offers it.
- **Source:** Classifier-Free Diffusion Guidance, https://arxiv.org/pdf/2207.12598, experiments and discussion.
- **Kind:** measured, by the authors, on small pictures. The last sentence is this library's advice.
- **Current?** The trade-off is general. Many consumer tools hide the setting.
- **Find on page:** "decreasing sample variety" ; "run two forward passes"

#### B2. The slow clean-up can be cut from many steps to between one and four
- **Track:** status: current | by: Stanford (Jiaming Song and others); Stability AI (Axel Sauer and others) | from: expert | published: 2020-10-06 | checked: 2026-12-28 | shelf: 365d | about: diffusion, inference, images
- **What it says:** Early models needed up to 1,000 steps. In 2020 a better way of stepping gave good pictures 10 to 50 times faster with no change to training. In 2023, a fast model trained to imitate a slow one matched a leading open model of the day in four steps.
- **Source:** Denoising Diffusion Implicit Models, https://arxiv.org/abs/2010.02502; Adversarial Diffusion Distillation, https://arxiv.org/abs/2311.17042. Abstracts only.
- **Kind:** measured, by the authors.
- **Current?** The methods stand; the models are old. One-step research is in B3.
- **Find on page:** "faster in terms of wall-clock time" ; "in only four steps"

#### B3. One-step methods are improving, but a Google DeepMind expert says they still lean on diffusion
- **Track:** status: current | by: Mingyang Deng, Kaiming He and others; Google DeepMind (Sander Dieleman) | from: expert | published: 2026-02-04 | checked: 2026-12-28 | shelf: 365d | about: diffusion, inference, architectures, images
- **What it says:** "Drifting models" do the gradual improvement during training, so making a picture takes one step. They set a record for one-step methods on a standard test, but the authors could not make them work there without a ready-trained feature reader. Dieleman doubts for that reason that they will scale. He also reviews flow maps, which learn to jump along the path in big leaps. Those are cheaper to run but much harder to train, and every version so far is built up from diffusion.
- **Source:** Generative Modeling via Drifting, https://arxiv.org/html/2602.04770v2, results and limitations. Learning the integral of a diffusion model, https://sander.ai/2026/05/06/flow-maps.html, read in part.
- **Kind:** measured, by the authors, on labelled pictures and not text prompts; and one practitioner's opinion.
- **Current?** No product built this way was found.
- **Find on page:** "we were unable to make our method work on ImageNet without" ; "skeptical about the scalability of this approach"

#### B4. ControlNet makes a picture follow an outline, depth map or body pose
- **Track:** status: current | by: Stanford (Lvmin Zhang, Anyi Rao, Maneesh Agrawala) | from: expert | published: 2023-02-10 | checked: 2026-12-28 | shelf: 365d | about: diffusion, images, open-weights
- **What it says:** The big model is frozen. A trainable copy of part of it reads the control picture and feeds hints in, starting from zero so that it does no harm at first. Training worked with fewer than 50,000 examples as well as with over a million. This gives layout control that words alone cannot.
- **Source:** Adding Conditional Control to Text-to-Image Diffusion Models, https://arxiv.org/abs/2302.05543. Abstract only.
- **Kind:** measured, by the authors, on Stable Diffusion.
- **Current?** Still the standard example for open models. What commercial tools use inside was not checked; several now accept sketches, masks or boxes directly (D1, D3).
- **Find on page:** "ControlNet locks the production-ready large diffusion models"

#### B5. A model can learn one person or product from a few photos, but keeping that identity through edits is still a weak point
- **Track:** status: current | by: Google Research and Boston University (Nataniel Ruiz and others); Mengwei Ren, Xuaner Zhang, Zhihao Xia | from: expert | published: 2022-08-25 | checked: 2026-12-28 | shelf: 365d | about: images, fine-tuning, benchmarks
- **What it says:** DreamBooth (2022) retrained a model on a few photos so that a made-up word stood for that subject. Newer tools mostly take reference pictures in the prompt instead. A September 2026 comparison of the approaches, including GPT Image 2 and a Nano Banana model, found that good pictures and good instruction following do not mean the person still looks like themselves. Identity slipped most with repeated edits, small subjects and several subjects in one picture.
- **Source:** DreamBooth, https://arxiv.org/abs/2208.12242; Persistent Identity Preservation in Generative Image Models, https://arxiv.org/abs/2609.04151. Abstracts only.
- **Kind:** measured. The 2026 authors were testing their own identity system, PHOTA, against the rest.
- **Current?** The 2026 models tested have been followed by newer ones that claim better consistency (D1, D3); an outside test of some of them is in F6.
- **Find on page:** "just a few images of a subject" ; "identity degradation becomes more pronounced under iterative edits"

#### B6. Long video drifts because the model builds on its own mistakes, and training it on its own output helps
- **Track:** status: current | by: Self Forcing authors | from: expert | published: 2025-06-09 | checked: 2026-12-28 | shelf: 365d | about: video, diffusion, inference
- **What it says:** A model that makes video a piece at a time learns from perfect earlier frames, but in use it must continue from its own imperfect ones, so errors pile up. Self Forcing trains it on frames it made itself. The authors report live streaming video with under a second of delay on one chip, at the quality of much slower models.
- **Source:** Self Forcing, https://arxiv.org/abs/2506.08009. Abstract only.
- **Kind:** measured, by the authors.
- **Current?** Drift is still a stated limit: Black Forest Labs advises building FLUX 3.1 scenes one short shot at a time (D5).
- **Find on page:** "conditioned on their own imperfect outputs"

### C. Who leads, what it costs and who uses it

#### C1. GPT Image 2.6 at top quality leads blind votes at making pictures, and Nano Banana 3 is a little behind at about a sixth of the price
- **Track:** status: current | by: Artificial Analysis | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: images, leaderboards, pricing, gpt-image-2.6, google
- **What it says:** People compare two pictures without knowing the makers, and the results become a rating. GPT Image 2.6 Sunburst (max) had 1265, with an error range of about 13 either way. Nano Banana 3 had 1214. By the usual formula, that gap means the leader wins about 57 of 100 comparisons. Listed prices per 1,000 pictures were $210.72 for GPT Image, $33.60 for Nano Banana 3, $15 for FLUX 3.1 Image Fast (1185) and $10 for Muse Image 2 (1186).
- **Source:** AA-Image-T2I v2.1 Leaderboard, https://artificialanalysis.ai/image/leaderboard/text-to-image. Whole table read.
- **Kind:** measured. An independent tester; the voters are its own evaluators. The 57% is this library's sum. GPT Image was run at its top quality setting, so cheaper settings exist.
- **Current?** True on the day read. Four models on the board were under 30 days old. Midjourney is not on it.
- **Find on page:** "GPT Image 2.6 Sunburst (max)"

#### C2. For editing pictures, Microsoft's MAI-Image-2.7 is level with GPT Image 2.6
- **Track:** status: current | by: Artificial Analysis | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: images, leaderboards, pricing, microsoft, gpt-image-2.6
- **What it says:** On changing a picture from a written instruction, MAI-Image-2.7 had 1220 and GPT Image 2.6 Sunburst 1213, which is a tie given error ranges of about 13. MAI's listed price was $34.82 per 1,000, against $210.72. Nano Banana 3 had 1190, FLUX 3.1 Image (Quality) 1168 and Muse Image 2 1161.
- **Source:** AA-Image-Editing v2.1 Leaderboard, https://artificialanalysis.ai/image/leaderboard/editing. Whole table read.
- **Kind:** measured. Independent; blind votes on single edits, not long editing sessions (F1).
- **Current?** True on the day read.
- **Find on page:** "MAI-Image-2.7 currently leads"

#### C3. Kling 4.5 and Muse Video 2 tie at video from text, Kling leads at animating a picture, and Veo 3.1 is far down
- **Track:** status: current | by: Artificial Analysis | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: video, leaderboards, pricing, muse-video-2, veo-3.1, chinese-labs
- **What it says:** For text to video with sound, Kling 4.5 Preview had 1269 and Muse Video 2 had 1262, a tie given error ranges of about 14. Prices per minute were $14.76 and $4.80, but Muse was run at 720p. ByteDance's Seedance 2.6 was third at 1238 and $37.32. Gemini Omni Flash 1.2 had 1149. Veo 3.1 was 36th at 962 and $24. When starting from a picture, Kling led alone (1246), Seedance was second and Muse fell to a group sharing third.
- **Source:** AA-Video-T2V v2.1, https://artificialanalysis.ai/video/leaderboard/text-to-video, "With Audio"; AA-Video-I2V v2.1, https://artificialanalysis.ai/video/leaderboard/image-to-video. Whole tables read.
- **Kind:** measured. Independent; blind votes on clips. Muse was tested at 720p, others at 1080p where offered.
- **Current?** Six or seven models on each board were under 30 days old. Kling 4.5 is still a preview. Runway is not listed.
- **Find on page:** "Kling 4.5 Preview currently leads"

#### C4. Open models trail furthest at making pictures and less at editing and video, and a mid-ranked one runs on a home graphics card
- **Track:** status: current | by: Artificial Analysis; The Decoder (Matthias Bastian) | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: images, video, open-weights, leaderboards, startups, chinese-labs
- **What it says:** "Open" here means the weights can be downloaded. The best open model at making pictures had 1094 against the leader's 1265. At editing them it was 1130 against 1220. The best open video model, MiniMax H3, had 1162 against 1269 with sound, about level with Google's Omni Flash 1.2 (1149). FLUX 3 Image Klein (October 2026) has 5.6 billion parameters and scored 1037 at making pictures. A compact version fits a graphics card with 8 GB of memory and makes a picture in under 9 seconds on an RTX 4070. It is free for commercial use only by companies earning under $5 million a year.
- **Source:** AA-Image-T2I v2.1, https://artificialanalysis.ai/image/leaderboard/text-to-image; AA-Image-Editing v2.1, https://artificialanalysis.ai/image/leaderboard/editing; AA-Video-T2V v2.1, https://artificialanalysis.ai/video/leaderboard/text-to-video; The Decoder, https://the-decoder.com/black-forest-labs-open-weights-image-model-flux-3-image-klein-runs-on-consumer-gpus-with-just-8-gb-of-vram/.
- **Kind:** measured for ratings; reported for Klein, relaying its maker's claims.
- **Current?** True on the day read. The promised open "FLUX 3 Dev" was not found released. Check each licence.
- **Find on page:** "Ming-Image-0.2-Design currently leads among open weights models" ; "MiniMax H3 (768p) currently leads among open weights models" ; "free for commercial use by companies making under $5 million"

#### C5. People made more than 3 billion pictures a week with OpenAI's tools by September 2026
- **Track:** status: current | by: OpenAI | from: outside | published: 2026-09-08 | checked: 2026-12-28 | shelf: 365d | about: images, openai, adoption
- **What it says:** The count covers ChatGPT Images and the image models OpenAI sells to developers. A November news report put it at 4 billion a week.
- **Source:** Introducing ChatGPT Images 2.5, https://openai.com/index/introducing-chatgpt-images-2-5/. OpenAI launches Images 2.6, https://testingcatalog.com/openai-launches-images-2-6-with-gifs-and-image-reference.
- **Kind:** documented. A company counting its own use; the second figure is second-hand.
- **Current?** The latest figures found.
- **Find on page:** "more than 3 billion images" ; "4 billion images per week"

#### C6. Netflix said in July that about 300 of its 2026 titles had used generative AI, mostly in post-production
- **Track:** status: current | by: Netflix, reported by IBC and Fortune | from: outside | published: 2026-07-23 | checked: 2026-12-28 | shelf: 365d | about: video, creative-work, adoption, business
- **What it says:** The figure comes from Netflix's second-quarter results and counts any use, from early sketches to final effects, not films made by AI. Examples were bigger crowds, battle scenes and establishing shots. Netflix said some shots would otherwise have been cut. Its co-chief said 17 minutes of one documentary were made twice as fast and at half the cost of earlier options.
- **Source:** IBC, https://www.ibc.org/artificial-intelligence/news/netflix-uses-genai-on-300-titles-in-2026/22794. Fortune, https://fortune.com/2026/07/16/netflix-made-17-minutes-of-a-documentary-twice-as-fast-and-at-half-the-cost-amid-a-20-billion-projected-cost-for-content/, opening read.
- **Kind:** reported. The company's own claims to investors; one project's savings, not checked by anyone outside.
- **Current?** As of July. How crews and audiences react is in "Creative work, media and games".
- **Find on page:** "roughly 300 of its titles in 2026" ; "twice as fast and at half the cost"

### D. The main tools in December 2026

#### D1. Nano Banana 3 turns picture making into editing: pick an object, split into layers, export editable files
- **Track:** status: current | by: Google DeepMind (Bea Alessio, Nicole Segaran) | from: outside | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: images, google, design
- **What it says:** You can choose an object by tapping, doodling or describing it and change only that. The model can split a flat picture into background, objects and text, filling in what was hidden. It makes transparent backgrounds, matches exact colour codes, and exports SVG files with live text through the API or Google Flow. It draws at 1K or 2K and can enlarge to 4K or 8K. Every picture carries an invisible SynthID mark and origin data.
- **Source:** Nano Banana 3 brings precise creative control to your images, https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/. Read in full.
- **Kind:** documented. The maker's launch post. Features vary by product.
- **Current?** Google's newest image model on the day checked.
- **Find on page:** "Split any image into layers"

#### D2. Google's own card says Nano Banana 3 still has trouble with small text, keeping characters the same, and sometimes left and right
- **Track:** status: current | by: Google DeepMind | from: outside | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: images, google, gpt-image-2.5
- **What it says:** Listed weak points are small text (often blurry at 1K), long paragraphs, people or characters that do not always match the input picture, edits by mask or doodle that are only partly followed, occasional left and right mix-ups, and limits in 3D and factual accuracy. In Google's own tests it beat GPT Image 2.5 Sunburst on five of six editing tasks and tied on edits by mask or doodle. When making new pictures it lost clearly on colour control (1033 against 1146), and on text in pictures it scored 0.716 against 0.652, as graded by software.
- **Source:** Nano Banana 3 Model Card, https://deepmind.google/models/model-cards/nano-banana-3/, "Known Limitations" and "Results". Read in full. Earlier model: Gemini 3.1 Flash Image Model Card, https://deepmind.google/models/model-cards/gemini-3-1-flash-image/, "Known Limitations".
- **Kind:** documented. The comparisons are Google testing its own product, against a rival since updated.
- **Current?** Google listed much the same faults for its February 2026 model, so they are persistent.
- **Find on page:** "Occasional confusion around spatial localisation"

#### D3. OpenAI's Images 2.5 and 2.6 come in a fast version and a careful one, and add marked-up edits and vector export
- **Track:** status: current | by: OpenAI; TestingCatalog | from: outside | published: 2026-09-08 | checked: 2026-12-28 | shelf: 120d | about: images, openai, gpt-image-2.5, gpt-image-2.6
- **What it says:** Flare is the everyday model and Sunburst the slower one for tighter control across edits. Images 2.5 (September) let people sketch a layout and pin comments on a picture. Images 2.6 (4 November) added short looping GIFs, SVG export, marked-up edits for developers, and a setting for how much the model plans first. OpenAI suggests low planning for quick edits and more for crowded scenes.
- **Source:** Introducing ChatGPT Images 2.5, https://openai.com/index/introducing-chatgpt-images-2-5/. OpenAI launches Images 2.6, https://testingcatalog.com/openai-launches-images-2-6-with-gifs-and-image-reference.
- **Kind:** documented for 2.5; reported for 2.6, second-hand. OpenAI's claims of steadier multi-edit results are its own.
- **Current?** 2.6 is the newest found.
- **Find on page:** "tighter control across edits" ; "new complexity parameter controls how much planning"

#### D4. Midjourney V9 handles long prompts, paragraphs of text and simple diagrams, and has a new editing model
- **Track:** status: current | by: The Decoder (Matthias Bastian) | from: outside | published: 2026-12-11 | checked: 2026-12-28 | shelf: 120d | about: images, startups
- **What it says:** Midjourney is moving everyone to V9. It adds a Thinking mode for harder requests, a 4K enlarger, and an editing model that keeps faces and characters steadier. The website shows a preview as you type. V8.2 can still be chosen. Midjourney says saved personal styles, moodboards and style codes (sref) from earlier versions should keep working.
- **Source:** Midjourney is back with a major V9 update, https://the-decoder.com/midjourney-is-back-with-a-major-v9-update-to-its-ai-image-generator/. Read in full.
- **Kind:** reported. Second-hand from Midjourney, whose own pages could not be read.
- **Current?** Newest version. It is missing from the independent boards in C1 and C2, so its rank is unknown.
- **Find on page:** "there's a new Thinking mode"

#### D5. Black Forest Labs trains one model family on pictures, video, sound and robot actions, and its strength is working from references
- **Track:** status: current | by: Black Forest Labs | from: outside | published: 2026-12-09 | checked: 2026-12-28 | shelf: 120d | about: images, video, robots, startups
- **What it says:** FLUX 3 (July 2026) learns from pictures, video and sound together, on the argument that each shows part of the same world. A robot-control branch uses the same base. FLUX 3.1 Video (December) mixes several pictures, clips and sound in one request to keep people and products the same across shots. The company says it ranks first on another site for that job. On Artificial Analysis's plain text-to-video board it scored 1097, below FLUX 3 at 1135. The company says very long videos, many references and action scenes are still hard, and advises short shots with one to three references.
- **Source:** FLUX 3.1 Video, https://bfl.ai/blog/flux-3-1-video; FLUX 3, https://bfl.ai/blog/flux-3. Both read in full. Ratings from C3's page.
- **Kind:** documented. The maker's pages. The two rankings test different jobs.
- **Current?** Newest version.
- **Find on page:** "build scenes one short shot at a time" ; "native action prediction into FLUX 3"

#### D6. Meta's Muse Video 2 makes clips of up to 30 seconds with sound and joins scenes into longer stories
- **Track:** status: current | by: Meta | from: outside | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: video, images, meta, muse-video-2
- **What it says:** It can extend a clip, carrying over motion, light and sound, and use a picture or video as a reference for characters. For a longer story, the Muse assistant makes several scenes and puts them together. Muse Image 2 came out with it. Both are in Meta's apps and sold to developers. Output made in Muse or Meta AI carries an invisible mark.
- **Source:** Tell Your Story With New Muse Image and Video Features, https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/. Read in full.
- **Kind:** documented. The maker's announcement, with no test results. Independent ratings are in C1 and C3.
- **Current?** Twelve days old when checked.
- **Find on page:** "up to 30 seconds long"

#### D7. Kling 4.5 Preview makes up to 45 seconds in one go, with a cheap draft mode to test ideas first
- **Track:** status: current | by: Kuaishou (Kling AI); TechNode | from: outside | published: 2026-12-14 | checked: 2026-12-28 | shelf: 120d | about: video, chinese-labs
- **What it says:** One prompt can set the order of shots, camera moves, dialogue and pacing. Draft mode gives a rough 480p version to check before paying for 1080p. Subscribers have it now; developer access is limited to selected firms. ByteDance answered two days later with Seedance 2.6, aimed at editing and extending existing clips.
- **Source:** Kling 4.5 Preview is Now Live, https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access, opening sections. TechNode on Seedance 2.6, https://technode.com/2026/12/16/bytedance-launches-seedance-2-6-with-improved-video-editing-and-extension/.
- **Kind:** documented by the maker; Seedance is reported.
- **Current?** A preview, so details may change before full release.
- **Find on page:** "Up to 45 Seconds in a Single Generation" ; "strengthening reference-based generation, video editing and clip extension"

#### D8. Google is replacing Veo with Gemini Omni in the Gemini app, and Omni edits video by conversation
- **Track:** status: current | by: Google | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: video, google, gemini-omni-1.2, veo-3.1
- **What it says:** Omni was announced on 19 May 2026. It takes text, pictures, sound and video, and each instruction builds on the last. The app makes 10-second clips that can be extended, and needs a paid plan. Omni 1.2 Flash followed on 5 November, though the app page still named 1.1 when read. Its card says it can also change what people say in a video, and that Google is holding this back while it works out how to release it safely.
- **Source:** Gemini Omni, https://gemini.google/overview/video-generation/; Introducing Gemini Omni, https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-omni/; Omni 1.2 Flash Model Card, https://deepmind.google/models/model-cards/gemini-omni-flash/.
- **Kind:** documented. The maker's pages.
- **Current?** As stated on the live page.
- **Find on page:** "will replace Veo in the Gemini app" ; "Every instruction builds on the last" ; "capable of changing people's speech"

#### D9. For developers, Veo 3.1's preview versions are gone from the Gemini API but the full version remains on Google Cloud
- **Track:** status: current | by: Google (developer forum staff reply; Google Cloud docs) | from: outside | published: 2026-11-13 | checked: 2026-12-28 | shelf: 30d | about: video, google, veo-3.1, api
- **What it says:** A Google reply on its developer forum says the three Veo 3.1 preview models were shut down on 22 October 2026 and suggests Omni 1.2 Flash instead. Google Cloud's page lists Veo 3.1 and its Fast version as generally available, with retirement on 4 May 2027 or later. The Lite version there is still a preview with no date. So code that calls the preview names now fails, while the Cloud version still works.
- **Source:** Google AI Developers Forum, https://discuss.ai.google.dev/t/veo-models-missing-from-models-list-on-a-paid-tier-1-project/199067. Veo 3.1, Google Cloud, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/veo/3-1-generate.
- **Kind:** documented. Google's official Gemini API retirement page could not be read.
- **Current?** Check both pages before building on Veo.
- **Find on page:** "were shut down on October 22, 2026" ; "May 4, 2027 or later"

#### D10. Runway now carries rivals' models alongside its own video-editing model
- **Track:** status: current | by: Runway | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: video, images, startups
- **What it says:** In December 2026 Runway added Kling 4.5 Preview and Nano Banana 3 for paying users. Its own Aleph 2.0 (May 2026) edits footage you already have: change one frame and it changes the rest of the clip to match. Its own generator, Gen-4.5, is still offered. Since September it also runs inside Premiere Pro and After Effects. Developers can have it choose a video model for each request by cost, speed or quality.
- **Source:** Product updates and changelog, https://runway.com/changelog, 2026 entries.
- **Kind:** documented. The maker.
- **Current?** Live page. Runway is not on the video board in C3, so judge its own models by trying them.
- **Find on page:** "Kling 4.5 Preview is now available across Runway" ; "edits the rest of your video to match"

#### D11. Luma's current models are Ray3.2 for video and UNI-1.1 for pictures
- **Track:** status: current | by: Luma | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: video, images, startups
- **What it says:** Ray3.2 (June 2026) makes video from text, a picture or another video, and offers character references, keyframes (pictures fixed at set moments), a draft mode and high-dynamic-range output. UNI-1.1 makes pictures. Dream Machine, Ray2 and Photon, named in older guides, are out of date.
- **Source:** Luma's page for language models, https://lumalabs.ai/llms.txt. Read in full.
- **Kind:** documented. The maker, on a page written for AI systems to read.
- **Current?** Live page. No independent rating was looked up.
- **Find on page:** "Ray3.2 is Luma's current video model"

#### D12. Ideogram concentrates on lettering, layout and precise edits, and its downloadable weights are free only for some uses
- **Track:** status: current | by: Ideogram | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: images, design, open-weights, startups, pricing
- **What it says:** Ideogram 4 (June 2026) was its first model with downloadable weights, built for lettering in many languages, layout boxes and set colours. Version 4.6 (19 November 2026) adds edits limited by a mask, and led an outside test of keeping faces the same (F6). The free version 4 weights are for non-commercial use. Running them commercially on your own machines needs a paid licence, listed from $300 a month for 10,000 pictures. The product page says the 4.6 Dev weights are free for commercial use by businesses earning under $1 million a year. Pictures made in Ideogram's own app or API may be used commercially.
- **Source:** Ideogram 4.6, https://ideogram.ai/models/4.6; Licensing, https://ideogram.ai/licensing; Ideogram 4 README, https://raw.githubusercontent.com/ideogram-oss/ideogram4/main/README.md.
- **Kind:** documented. The maker. Its launch post called version 4 open "with a commercial license", which meant the paid one.
- **Current?** Newest version found. The licensing page also links a non-commercial agreement for 4.6, so read the licence before building on it.
- **Find on page:** "business earns under $1 million a year" ; "Commercial deployments should use Self-Serve or Enterprise" ; "first open-weight text-to-image model"

#### D13. Adobe Firefly has become a hub for several companies' models inside Adobe's editing software
- **Track:** status: current | by: KreatorFlow News | from: outside | published: 2026-11-10 | checked: 2026-12-28 | shelf: 120d | about: images, video, creative, design, business
- **What it says:** At its November 2026 conference Adobe named ByteDance, Google, Kling, OpenAI and ElevenLabs as partners whose models run in Firefly beside its own. Premiere gained a tool that makes video, sound effects and music in the editing timeline. Most of what was announced was still in beta or preview. Adobe's "commercially safe" claim is about its own Firefly models (K3).
- **Source:** Adobe MAX 2026 brings partner AI models and agents deeper into Firefly and Premiere, https://kreatorflow.ai/news/adobe-max-2026-firefly-premiere. Read in full.
- **Kind:** reported. A small news site summarizing Adobe, whose own pages could not be read.
- **Current?** Seven weeks old when checked.
- **Find on page:** "Firefly is no longer limited to Adobe's own models"

### E. What happened to Sora

#### E1. OpenAI closed the Sora app on 26 April 2026 and the developer service on 24 September
- **Track:** status: history | by: OpenAI | from: outside | published: live | checked: 2026-12-28 | shelf: never | about: video, openai, sora-2
- **What it says:** The closure was announced in late March, about six months after Sora 2 and its app. OpenAI says it will permanently delete users' Sora data after any final export period, and urges people to export now at sora.chatgpt.com/sunset.
- **Source:** What to know about the Sora discontinuation, https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation. Read in full.
- **Kind:** documented. OpenAI's help page.
- **Current?** Done. Do not recommend Sora. Anyone with work there should export it.
- **Find on page:** "The Sora API was discontinued on September 24, 2026"

#### E2. OpenAI pointed to computing demand; reporting says Sora was losing users and costing about $1 million a day
- **Track:** status: history | by: OpenAI spokesperson; The Wall Street Journal, via TechCrunch | from: outside | published: 2026-03-25 | checked: 2026-12-28 | shelf: never | about: video, openai, sora-2, compute, business
- **What it says:** OpenAI told Information Age that, as demand for computing grows, the Sora team would work on simulating the world to help robots. It said it had to put computing where it was most valuable. TechCrunch's summary of a Wall Street Journal investigation said users peaked near a million, then fell below 500,000. It also said Disney, which had agreed to a $1 billion deal, heard less than an hour before the public.
- **Source:** Information Age, https://ia.acs.org.au/article/2026/openai-shutting-down-sora-video-generator.html; TechCrunch, https://techcrunch.com/2026/03/29/why-openai-really-shut-down-sora/. Both read in full.
- **Kind:** reported. The statement was given directly to Information Age. The figures are second-hand; the Journal article was not read.
- **Current?** A record of March 2026.
- **Find on page:** "compute demand grows" ; "roughly $1 million every day"

### F. What still goes wrong with pictures, and how it is measured

#### F1. Mistakes pile up over repeated edits: a leading early-2026 model had everything right 79% of the time after one edit and 49% after three
- **Track:** status: current | by: Adobe and Boston University (Dahye Kim, Eli Shechtman and others) | from: expert | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: images, benchmarks, google, openai
- **What it says:** The test, EdiVal-Bench, asks whether every edit so far has worked. Nano Banana 2 went from 78.9% to 62.8% to 48.6% over three edits. GPT Image 1.5 was almost the same (47.3% after three). The scores depend on the judge: with the test's original grading software, Nano Banana 2 had 38.6% after three. Parts that should not change also shift. In a separate check on 100 pictures, GPT Image 2.5 Sunburst altered the background more with each of five edits. One open model told 100 times to "keep the image unchanged" ended up losing the picture. The authors' new training method greatly reduced this.
- **Source:** ReCAST: Long-Horizon Multi-Turn Image Editing via Sequential Resampling, https://arxiv.org/pdf/2612.14085, results. The test itself: EdiVal-Agent, https://arxiv.org/html/2509.13399v2.
- **Kind:** measured. A preprint by authors proposing their own remedy, graded by software; closed models were scored on part of the test (360 of 572 sequences for Nano Banana 2).
- **Current?** Nano Banana 3 and GPT Image 2.6 were not tested. GPT Image 2.5 was checked only for background drift, not for whether its edits were right. A separate test of faces after five edits does include Nano Banana 3 (F6).
- **Find on page:** "78.9/62.8/48.6" ; "fraction of images for which all edits up to"

#### F2. A popular test of prompt following wore out; on its harder replacement, people judged the best model fully right only 36% of the time
- **Track:** status: current | by: University of Washington, Meta and others (Amita Kamath and others) | from: expert | published: 2025-12-18 | checked: 2026-12-28 | shelf: 365d | about: images, benchmarks, evals, judges
- **What it says:** GenEval uses software to check objects, counts, colours and positions. It matched people's judgment when new, but by late 2025 it was off by as much as 17.7 points, and people scored the best model at 96.7% on it. GenEval 2 combines more demands in one prompt. There the best of eight models, Qwen-Image with its prompts expanded first, got 85.3% of single details right but only 35.8% of whole prompts. Counting, spatial relations and actions between objects were weakest.
- **Source:** GenEval 2, https://arxiv.org/html/2512.16853v1, introduction, human study and results.
- **Kind:** measured, with human judges. A preprint.
- **Current?** The models are from 2025 and newer ones will do better. The lesson holds: one missed detail fails the picture, and fixed automatic judges go stale. Distrust old GenEval scores.
- **Find on page:** "the top-performing model achieves only 35.8% accuracy"

#### F3. On very demanding prompts, the better of four older tools lost points mainly on counting and geometry, the weaker ones more often on garbled text
- **Track:** status: current | by: Sajjad Abdoli and others | from: expert | published: 2026-08-15 | checked: 2026-12-28 | shelf: 120d | about: images, benchmarks, google
- **What it says:** Four tools were run on 48 hard prompts. Nano Banana Pro scored 84.8 of 100, FLUX.2 82.3, Ideogram 3.0 65.7 and Hunyuan 3.0 63.3. OpenAI's models were not included.
- **Source:** Benchmarking Frontier Text-to-Image Models on Image-Description Prompts, https://arxiv.org/abs/2608.14976. Abstract only.
- **Kind:** measured. A small preprint in which AI models wrote the marking scheme and did the marking, one of them made by a contestant (Google). The gap between the top two may be chance. The score counts partial credit, so it cannot be compared with F2.
- **Current?** All four tools have newer versions.
- **Find on page:** "primarily lose points through object miscounting and geometric artifacts"

#### F4. Blind picture leaderboards can be unmasked, because software can recognize each model's style
- **Track:** status: current | by: Ali Naseh, Amir Houmansadr and others | from: expert | published: 2026-01-14 | checked: 2026-12-28 | shelf: 365d | about: images, leaderboards, evals, security
- **What it says:** Using 150,000 pictures from 22 models, the authors showed that a simple computer method can tell, with high accuracy, which model made a picture. Some prompts make it nearly certain. Anyone who can identify the maker could vote for a favourite, so they call for stronger protection. They showed the weakness, not that a named board had been rigged or that ordinary voters can tell by eye.
- **Source:** Identifying Models Behind Text-to-Image Leaderboards, https://arxiv.org/abs/2601.09647. Abstract only.
- **Kind:** measured. A preprint.
- **Current?** Most relevant to boards open to the public. Artificial Analysis says its ratings use its own validated evaluators (C1).
- **Find on page:** "such anonymity can be easily broken"

#### F5. Gary Marcus says picture quality has raced ahead of any grasp of parts and wholes
- **Track:** status: partly | by: Gary Marcus | from: expert | published: 2025-08-27 | checked: 2026-12-28 | shelf: 120d | about: images, reasoning, google | see: F2
- **What it says:** Trying the first Nano Banana, he got a wrongly labelled diagram of a tandem bicycle. He argues that more scale improves the look far more than the understanding of how parts fit together.
- **Source:** What scaling does and doesn't buy you, https://garymarcus.substack.com/p/what-scaling-does-and-doesnt-buy. Read in full.
- **Kind:** opinion. A long-standing critic, with single examples.
- **Current?** The model is several versions old and his example was not re-run. The broader tests in F2 and F3 found the same kind of weakness, but shrinking.
- **Find on page:** "struggle with compositionality"

#### F6. In an outside test of whether a face survives five edits, Ideogram 4.6 came first and Nano Banana 3 fifth
- **Track:** status: current | by: Rapidata | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: images, benchmarks, leaderboards, google, microsoft, startups
- **What it says:** Each model made five everyday edits in a row to 199 photos of real people, none of them about the face. People then judged which final face looked more like the original. Ideogram 4.6 scored 1820 and Ideogram 4.5 1799, a tie given error ranges of about 26. Seedream 5.5 had 1725, FLUX 3 Image 1642 and Nano Banana 3 1517. MAI-Image-2.7, which ties for first on single edits (C2), had only 1131. The score covers likeness of faces, not whether each edit was right.
- **Source:** Multi-Step Image Editing (Identity Drift), https://www.benchmark.ai/multi-step-image-edit. Top 12 of 28 models read; the rest were hidden.
- **Kind:** measured. Rapidata sells human ratings to model makers. Ideogram ran at its high-quality precise-edit setting and Nano Banana 3 at high thinking.
- **Current?** True on the day read. No OpenAI model was among the 12 shown, so where GPT Image 2.6 stands is not known here.
- **Find on page:** "199 photographs of real people" ; "Ideogram 4.6 (Precise Edit, High Quality)"

#### F7. Image models often draw something the prompt only mentions, and what helps is leaving the word out
- **Track:** status: current | by: University of Tokyo, National Institute of Informatics and others (Jiahao Huang, Akiko Aizawa) | from: expert | published: 2026-11-12 | checked: 2026-12-28 | shelf: 365d | about: images, prompting, benchmarks
- **What it says:** The 698 test prompts mention something that should not be plainly shown: it is absent, imagined, a figure of speech ("fierce as a tiger") or hidden from view. All eight systems drew it wrongly, in 41% to 73% of pictures. The three commercial systems (GPT-Image-1.5, the first Nano Banana and Ideogram 3) had largely solved simple "no X" prompts, but not the other kinds. On five open models, having another model rewrite the prompt first usually helped, mostly when the rewrite dropped the word. Saying that the thing was absent did much less. Rewriting did not help with hidden objects.
- **Source:** When Chekhov's Gun Fires Anyway, https://arxiv.org/html/2611.16630, introduction and section 6.2.
- **Kind:** measured. A preprint; an AI judge did the scoring, checked against 2,841 pictures labelled by people.
- **Current?** Recent, but newer commercial models were not tested. How to phrase what you don't want is in J2.
- **Find on page:** "on 41% to 73% of the images" ; "largely solved the templated negation prompts" ; "29 of the 30 generator"

### G. Do video models understand the physical world?

#### G1. In a controlled test, video models were accurate inside what they had seen and copied the nearest example outside it
- **Track:** status: current | by: ByteDance Research and Tsinghua University (Bingyi Kang and others) | from: expert | published: 2024-11-04 | checked: 2026-12-28 | shelf: 365d | about: video, diffusion, world-models, scaling
- **What it says:** Models were trained on simulated balls moving and colliding. For steady motion, one model's speed error was 0.012 on familiar speeds and 0.427 on new ones, even with 3 million training videos. More data and size helped with new mixes of familiar things but not with truly new cases. There, models matched the closest training clip, caring about colour first, then size, speed and shape. The authors conclude that scale alone will not teach physical laws.
- **Source:** How Far is Video Generation from World Model, https://arxiv.org/pdf/2411.02385, abstract and experiments.
- **Kind:** measured. Small models in a flat toy world, not commercial ones.
- **Current?** No re-test on large commercial models was found.
- **Find on page:** "color > size >"

#### G2. [Replaced 28 Dec 2026, see G3] In early 2025 the best video model scored 29.5 out of 100 on filmed physics experiments
- **Track:** status: replaced | by: INSAIT and Google DeepMind (Saman Motamed, Robert Geirhos and others) | from: expert | published: 2025-01-14 | checked: 2026-12-28 | shelf: never | about: video, benchmarks, world-models | see: G3
- **What it says:** Physics-IQ shows a model the start of a real experiment and compares its continuation with what happened. Two real takes of the same scene define 100. Among Sora, Runway, Pika and others, physical accuracy was unrelated to how realistic the video looked.
- **Source:** Do generative video models understand physical principles?, https://arxiv.org/pdf/2501.09038, abstract and results.
- **Kind:** measured. A research test; Google also makes video models.
- **Current?** On 2026-12-28: the test was revised in June 2026 and newer models are ranked on the new version. The two scales differ, so do not compare the numbers.
- **Find on page:** "with the best model scoring 29.5%"

#### G3. On the revised physics test, commercial models with standard prompts score about 25 to 42 of 100; most higher scores use custom prompts, several tries or both
- **Track:** status: current | by: Physics-IQ Verified team (Tim Rädsch, Robert Geirhos and others) | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: video, benchmarks, leaderboards, world-models, veo-3.1
- **What it says:** Starting from one picture, with the test's recommended prompts and no picking of the best try, Seedance 2.5 scored 42.4, Gemini Omni 1.1 Flash 35.3, Veo 3.1 Lite 31.8 and Sora 2 26.5. The best entry, Nvidia's Cosmos3-Super, reached 55.1 by picking the best of eight tries with expanded prompts. Prompts matter by themselves: Odyssey-3 scored 41.0 with the recommended prompts and 48.8 with custom ones. Given several starting frames, the best was 66.1, again with custom prompts and the best of eight tries. The top entry of all, 69.3, used no video model: a Gemini 4 Neon coding agent wrote and rendered a simulation.
- **Source:** Physics-IQ benchmark repository, https://github.com/google-deepmind/physics-IQ-benchmark, "Leaderboard"; also shown at https://physics-iq-verified.anates.ai. Physics-IQ Verified, https://arxiv.org/abs/2606.18943, abstract.
- **Kind:** measured. Teams submit their own scores under published rules. The two websites are the same leaderboard, not separate checks.
- **Current?** As read on the day. The simulation entry was five days old. December's new video models were not listed.
- **Find on page:** "agent simulates the physics and renders it" ; "refines 57.6"

#### G4. Six video generators looked good but none did well at keeping two objects to the same physical law
- **Track:** status: current | by: Principia authors (Varun Varma Thozhiyoor, Anand Bhattad and others) | from: expert | published: 2026-09-03 | checked: 2026-12-28 | shelf: 365d | about: video, world-models, benchmarks
- **What it says:** Principia puts two objects in one scene and checks that their motions relate as gravity, friction or momentum require. A score of 1 means the law holds exactly. Averaged over eight kinds of motion, no model passed 0.42, though all scored about 0.8 on a standard visual quality test. Results varied widely: Google's Omni reached 0.85 on friction but 0.05 on momentum. Veo 3.1 averaged 0.38. AI models asked to spot the errors were right 67% of the time at best, and most were near chance.
- **Source:** Principia: Relational Physics Tests for Video Models, https://arxiv.org/pdf/2609.04200, abstract, scoring and generator results.
- **Kind:** measured. A preprint.
- **Current?** December 2026 models came later. An AI judge is not a safe way to check a clip's physics.
- **Find on page:** "no model exceeds 0.42"

#### G5. Video models often ignore the gravity, friction or speed you ask for, and still look natural
- **Track:** status: current | by: Rasul Khanbayov and a co-author; Yuhan Li, Xiaodan Liang and others | from: expert | published: 2026-09-05 | checked: 2026-12-28 | shelf: 365d | about: video, world-models, benchmarks
- **What it says:** In one study, two of three open models settled on one of a few fixed wrong values, chosen by the random starting seed and not by the request. In another, the best of ten models had errors more than ten times those of correct videos. Extra training on 72,000 simulated clips reduced the errors.
- **Source:** PhysWeep, https://arxiv.org/abs/2609.06207; PhysResponse, https://arxiv.org/abs/2611.24419. Abstracts only.
- **Kind:** measured. Two preprints. The first applies only where motion could be tracked.
- **Current?** Recent. For a clip that must be physically right, use a simulation (G3).
- **Find on page:** "selected by the sampling seed" ; "over an order of magnitude"

#### G6. [Disputed] Google DeepMind researchers say video models are becoming general-purpose vision models
- **Track:** status: disputed | by: Google DeepMind (Thaddäus Wiedemer and others) | from: expert | published: 2025-09-24 | checked: 2026-12-28 | shelf: 365d | about: video, vision, reasoning, world-models, veo-3 | see: G7
- **What it says:** Across 18,384 videos, Veo 3 did things it was not trained for: outlining objects, finding edges, editing pictures, and solving simple mazes and symmetry puzzles. Purpose-built tools were still better, but Veo 3 clearly beat Veo 2. The authors expect video models to do for vision what language models did for text.
- **Source:** Video models are zero-shot learners and reasoners, https://arxiv.org/pdf/2509.20328, abstract, introduction and methods.
- **Kind:** measured. Google testing its own model. The service rewrites prompts with a language model, and the authors say some answers probably came from that.
- **Current?** A related 2026 result, an image model lightly retrained for vision, is in "Machine learning and neural networks - the basics", H12.
- **Find on page:** "Analyzing 18,384 generated videos"

#### G7. [Disputed] A 2026 test found leading video models under 25% on logic tasks and near zero on interactive ones
- **Track:** status: disputed | by: CLVG-Bench authors (Xiaotian Zhang, Zuozhu Liu and others) | from: expert | published: 2026-04-21 | checked: 2026-12-28 | shelf: 365d | about: video, reasoning, world-models, benchmarks | see: G6
- **What it says:** More than 1,000 hand-made items cover physical simulation, logic and interaction. Models such as Seedance 2.0 managed some of the tasks but fell far short where the video had to follow from reasoning.
- **Source:** How Far Are Video Models from True Multimodal Reasoning?, https://arxiv.org/abs/2604.19193. Abstract only.
- **Kind:** measured. A preprint; graded by the authors' own AI judge.
- **Current?** Tested spring 2026 models. It used harder and different tasks from G6, so both results can be true.
- **Find on page:** "fall substantially short with logically grounded"

### H. Do they copy their training pictures?

#### H1. Diffusion models can reproduce training pictures, mostly ones repeated many times
- **Track:** status: current | by: Google, DeepMind, ETH Zurich, Princeton and UC Berkeley (Nicholas Carlini and others) | from: expert | published: 2023-01-30 | checked: 2026-12-28 | shelf: 365d | about: images, diffusion, data, privacy, copyright
- **What it says:** The team took the 350,000 most repeated pictures in Stable Diffusion's training data and made 500 attempts at each caption. Among the 175 million pictures made, they found near-exact copies of 94 training pictures, or 109 counting those judged by eye. Google's Imagen copied more: 23 of its 1,000 most repeated pictures. Of these, 58% showed a recognizable person. In a separate experiment with small models trained on 50,000 tiny pictures, 1,280 (2.5%) could be pulled out, and removing repeats cut that only to 986.
- **Source:** Extracting Training Data from Diffusion Models, https://arxiv.org/pdf/2301.13188, sections 4 and 7.
- **Kind:** measured. An attack aimed at the likeliest cases. It shows copying is possible, not how often ordinary use does it.
- **Current?** Models from 2022. A search found no equal test on 2026 commercial models. Legal meaning is in "Copyright, licensing and training data".
- **Find on page:** "we find 94 images are" ; "regenerates 986 examples"

#### H2. With enough pictures, two models trained on different sets learn nearly the same thing, so they are not just copying
- **Track:** status: current | by: New York University and Flatiron Institute (Zahra Kadkhodaie, Eero Simoncelli, Stéphane Mallat and others) | from: expert | published: 2023-10-04 | checked: 2026-12-28 | shelf: 365d | about: diffusion, data, machine-learning
- **What it says:** Two networks that shared no training pictures ended up with almost the same clean-up function, and their pictures were good and different from the training ones. The authors trace this to a built-in leaning of such networks toward smooth areas and contours.
- **Source:** Generalization in diffusion models arises from geometry-adaptive harmonic representations, https://arxiv.org/abs/2310.02557. Abstract only.
- **Kind:** measured. A prize-winning paper at a peer-reviewed conference; small research models.
- **Current?** Fits later work (H3).
- **Find on page:** "non-overlapping subsets of a dataset learn nearly the same score function"

#### H3. Good pictures come early in training and copying comes later, and the gap grows with more data
- **Track:** status: current | by: ENS Paris and Bocconi University (Tony Bonnaire, Raphaël Urfin, Giulio Biroli, Marc Mézard) | from: expert | published: 2025-05-23 | checked: 2026-12-28 | shelf: 365d | about: diffusion, data, machine-learning
- **What it says:** The time to reach good quality stayed the same whatever the number of training pictures. The time at which copying starts grew in step with that number. Stopping in between avoids copying even in a network big enough to memorize everything. A 2026 preprint adds that signs of overfitting during training did not show up as copied pictures in its tests.
- **Source:** Why Diffusion Models Don't Memorize, https://arxiv.org/abs/2505.17638; Beyond Sample Copying, https://arxiv.org/abs/2603.13419. Abstracts only.
- **Kind:** measured, plus theory. Small pictures and research models.
- **Current?** Not shown at the size of commercial models. It does not cancel H1, where repeated pictures were copied.
- **Find on page:** "increases linearly with the training set size" ; "does not translate into memorization in the generated samples"

### I. Claude, and drawing by writing code

#### I1. Claude reads pictures but cannot generate or edit them, and cannot tell if one is AI-made
- **Track:** status: current | by: Anthropic | from: anthropic | published: live | checked: 2026-12-28 | shelf: 120d | about: claude-lineup, images, vision
- **What it says:** The documentation calls Claude an image understanding model only. It also says not to rely on Claude to detect fake or synthetic pictures. No Anthropic research on image or video generators was found.
- **Source:** Vision, https://platform.claude.com/docs/en/build-with-claude/vision, limitations and FAQ.
- **Kind:** documented. The maker.
- **Current?** Live page. Claude can still draw through code (I2) or call another company's image tool if connected.
- **Find on page:** "Claude is an image understanding model only"

#### I2. Anthropic's route into visual work is code and connections to creative software
- **Track:** status: current | by: Anthropic | from: anthropic | published: 2026-04-28 | checked: 2026-12-28 | shelf: 120d | about: design, creative, connectors, claude-app
- **What it says:** Claude Design (17 April 2026) makes designs, prototypes and slides that can be edited afterwards. Later that month Anthropic added links to creative tools, among them Adobe's (50 or more tools), Blender and Affinity. It says Claude cannot replace taste or imagination. How to use these is in "Making things and creative work".
- **Source:** Claude for Creative Work, https://www.anthropic.com/news/claude-for-creative-work; Introducing Claude Design, https://www.anthropic.com/news/claude-design-anthropic-labs. Main sections.
- **Kind:** documented. Anthropic's announcements.
- **Current?** The list of connections may have grown.
- **Find on page:** "replace taste or imagination" ; "gives designers room to explore"

#### I3. Simon Willison finds graphics written as code more useful than image models for most design work
- **Track:** status: current | by: Simon Willison | from: expert | published: 2026-11-28 | checked: 2026-12-28 | shelf: 120d | about: images, video, design, coding-agents, gpt-6.3
- **What it says:** When a language model writes SVG, HTML or Blender code, every part can be changed later. Image models give a flat picture, glitch in fine detail and draw letters as shapes, though he grants they now hold up over several rounds of editing. He still picks image models for photorealism, and says he was wrong to think lacking one would hurt Anthropic. In December he showed GPT-6.3 Astra making a 30-second video by animating six generated pictures with its own code. Its realistic 3D parrot moved badly.
- **Source:** Code-driven AI illustrations are more useful than images from dedicated image models, https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/; GPT-6.3 Astra is a beast at video creation and 3D modeling, https://simonwillison.net/2026/Dec/13/astra-is-a-beast/. Both read in full.
- **Kind:** opinion. An independent developer, from a few examples.
- **Current?** The first post came ten days before Nano Banana 3, whose layers and SVG export narrow his point (D1).
- **Find on page:** "dedicated image models still have their place" ; "wrote a custom animation engine in C++"

#### I4. On maths diagrams, the best code-writing models were somewhat more exact than Google's image models, but their code failed more often
- **Track:** status: partly | by: Pandita AI (Harish Kashyap and others) | from: outside | published: 2026-08-09 | checked: 2026-12-28 | shelf: 365d | about: images, design, benchmarks, google, coding-agents, math, opus-4.6
- **What it says:** Nine language models writing code and two Google image models each had one try at redrawing 2,920 competition maths figures from a text description. On overlap of lines with the original, Gemini 3.1 Pro scored 0.095 and Claude Opus 4.6 0.089, against 0.077 to 0.079 for the image models. All are low. The code ran 71% of the time for Gemini and 89% for Opus; the image models almost always returned a picture. Wrong, missing or invented labels were the commonest fault in both kinds, and code that runs can still draw the wrong shape.
- **Source:** Math-Vision Diagrams, https://arxiv.org/html/2608.08964, Table 4 and error analysis.
- **Kind:** measured, by software comparing each result with the original figure. A small company's paper, accepted at the ICANN 2026 conference. Several other code-writing models did no better than the image models.
- **Current?** Partly: the leading models tested have newer versions, and maths figures are not posters or slides. This library's advice: use code when positions, counts or labels must be exact, then look at the result.
- **Find on page:** "structural advantage over text-to-image models on geometric precision" ; "compiles only 70.7% of the time"

### J. Asking for the picture or clip you want

Most of this is makers' advice, and none of the guides publishes a test of it. J3, J4, J5 and J14 are measurements.

#### J1. Makers' guides agree on the basics: describe what can be seen, quote any wording, give each reference a job, change one thing at a time
- **Track:** status: current | by: OpenAI; Black Forest Labs; Google Cloud; Kuaishou (Kling AI); Meta | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: images, video, prompting, openai, google, meta, gpt-image-2.6
- **What it says:** OpenAI says to start from the picture you need, then give subject, composition, style and limits, in whatever format is easiest to read and update. Kling says to replace phrases like "premium look" with what would be seen, such as light from behind and fine matte grain. All five say to state what each attached file is for. OpenAI, Black Forest Labs (which makes FLUX) and Google advise one change per round. Long prompts are not required: FLUX and Kling fill in short ones themselves, and both suggest adding only details you want to control.
- **Source:** Image prompting, https://developers.openai.com/api/docs/guides/image-prompting, 2.6 guide; Prompting Basics, https://docs.bfl.ai/guides/prompting_unified_basics; Kling 4.0 user guide, https://kling.ai/quickstart/kling-4-model-user-guide, "Write Effective Prompts" and questions; Nano Banana 3 guide, https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana; Meta's Muse Video 2 guide, https://dev.meta.ai/docs/skills/muse-video-2-guide.md.
- **Kind:** documented. Makers' advice, without published tests.
- **Current?** Read on the day checked. The Kling guide is for 4.0; no 4.5 guide was found.
- **Find on page:** "Refine one thing at a time" ; "Adjust one important detail at a time" ; "minimize abstract terms and negative instructions" ; "Make one change per turn"

#### J2. For things you don't want, most guides say to describe what should be there instead, but the exceptions differ by tool
- **Track:** status: current | by: Black Forest Labs; Meta; Kuaishou (Kling AI); Google Cloud; OpenAI | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: images, video, prompting, google, meta, openai
- **What it says:** FLUX 3 Image has no separate field for unwanted things and suggests "an empty promenade" over "no crowds". Meta says naming an unwanted item can make it appear, yet "no speech" and "no music" are the way to ask for those, and "no music" is sometimes ignored. Kling says only "no subtitles" and "no background music" are really needed. Google's Nano Banana 3 guide allows short exclusions such as "no logos". OpenAI says to state exclusions such as unwanted text or watermarks. Google Cloud's guide for Veo and Omni describes a negative prompt: list the things themselves ("wall, frame"), without "no" or "don't".
- **Source:** Technical Parameters, https://docs.bfl.ai/guides/prompting_unified_technical; Muse Video 2 guide, https://dev.meta.ai/docs/skills/muse-video-2-guide.md; Kling 4.0 user guide, https://kling.ai/quickstart/kling-4-model-user-guide; Video generation prompt guide, https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide, "Negative prompts". The OpenAI and Nano Banana guides are linked in J1.
- **Kind:** documented. Makers' advice. A test of the underlying fault is in F7.
- **Current?** Live pages. Check the guide for the tool you are using.
- **Find on page:** "FLUX 3 Image has no negative prompt field" ; "Naming an unwanted item can make it appear" ; "Negative prompts can increase the likelihood of errors" ; "using instructive language or words such as"

#### J3. When an image tool already rewrote prompts itself, having a chatbot write the prompt first made it miss more exact requirements
- **Track:** status: partly | by: New York University Abu Dhabi and others (Hanjun Luo, Hanan Salam) | from: expert | published: 2026-05-21 | checked: 2026-12-28 | shelf: 365d | about: images, prompting, evals, openai
- **What it says:** On tasks with strict requirements, giving the task text directly to OpenAI's GPT Image 1 met 69.6% of them. Prompts written from the same task by three leading language models averaged 47.1%. On Flux 1.1 Pro, which does not rewrite prompts, the language models helped a little: 32.2% rose to 37.5%. Skilled people did best on both, with 81.5% and 72.4%. On open creative tasks, forcing a rigid structure on the prompt gave little or nothing.
- **Source:** AtelierEval, https://arxiv.org/html/2605.22645, "Obs.2", "Obs.3" and Table 5. Accepted at ICML 2026.
- **Kind:** measured, by researchers; an AI judge did the scoring, checked against experts. That two rewriters clash is the authors' explanation, not something they tested.
- **Current?** Partly: GPT Image 1 is retired, and current tools were not tested. OpenAI's Responses API, FLUX 3 Image and Kling 4.0 still expand or revise prompts, by their makers' own guides (linked in J1 and J8), so try your own wording first when details must be exact.
- **Find on page:** "conflicts between external reasoning and internal rewriting" ; "skilled users are immune to this interference"

#### J4. In older tests, expanding a short prompt gave better-looking and more varied pictures, not ones closer to the request
- **Track:** status: partly | by: Google (Siddhartha Datta and others) | from: expert | published: 2023-12-27 | checked: 2026-12-28 | shelf: 365d | about: images, prompting, google
- **What it says:** Google trained a model to expand short requests for an image generator. People preferred the looks and variety of the results. On match to the request, people mostly saw no difference (70% rated equal in one comparison, the rest split evenly), and the software score fell by less than its margin of error. The authors say an expanded prompt can never be expected to match what the user meant better than the user's own words do. A 2025 study of open models also found more variety and better looks, with a lower match to the prompt.
- **Source:** Prompt Expansion for Adaptive Text-to-Image Generation, https://arxiv.org/html/2312.16720v1, results; the 2025 study, https://arxiv.org/html/2510.19557v2, results on expansion.
- **Kind:** measured. Google tested its own method; the 2025 study used software scores.
- **Current?** Partly: the models are far older than today's. Useful for exploring ideas, less so when you know what you want.
- **Find on page:** "more aesthetically pleasing and diverse" ; "well within the confidence intervals" ; "lead to lower consistency scores compared to vanilla guidance"

#### J5. For long clips, Alibaba found that turning a request into a detailed shot plan mattered far more than for short ones
- **Track:** status: current | by: Alibaba Wan team, Nanjing University and others (Yubo Zhu) | from: expert | published: 2026-09-24 | checked: 2026-12-28 | shelf: 365d | about: video, prompting, chinese-labs
- **What it says:** WanPE is a large language model trained to turn a request into a plan of shots, camera, light and sound. Sixty film professionals compared clips from the Wan3.0 video model without knowing the method. The score is the share of comparisons won, with "both good" counted as half. WanPE beat the unchanged request by 10.7, 16.3 and 18.8 points at 5, 10 and 15 seconds. At 30 seconds it scored 60.2 against 9.4. An early version also beat a carefully refined instruction to Gemini 3.1 Pro by 10.4 points.
- **Source:** WanPE, https://arxiv.org/html/2609.30221, section 3. The test set has 249 requests; the 30-second result uses only part of it.
- **Kind:** measured. A preprint by the company, on its own rewriter and video model. Wan3.0 may be built to expect detailed prompts.
- **Current?** Recent. It supports planning shots for long clips. It does not show that any chatbot's expansion gives the same gain.
- **Find on page:** "Prompt enhancement becomes increasingly important as the generation horizon grows"

#### J6. To keep a person or product the same, attach pictures from several angles, one subject each, and say what to take from each
- **Track:** status: current | by: Black Forest Labs; Meta; Kuaishou (Kling AI); OpenAI | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: images, video, prompting, meta, openai
- **What it says:** For FLUX 3.1 Video, use 3 or 4 angles of a product or a four-view sheet of a character, and say who stands left or right when there are two people. Meta asks for front, side and back views, and warns that pictures tend to outweigh text that contradicts them, so fix the pictures first. Kling says to name what each file supplies and what should not carry over. For a series of pictures, OpenAI makes one character image first, reuses it each time and repeats the defining details.
- **Source:** Omni Reference, https://docs.bfl.ai/guides/prompting_video_omni_reference; Muse Video 2 guide, https://dev.meta.ai/docs/skills/muse-video-2-guide.md, section 3; Kling 4.0 user guide, https://kling.ai/quickstart/kling-4-model-user-guide; Image prompting, https://developers.openai.com/api/docs/guides/image-prompting, "Keep a character consistent".
- **Kind:** documented. Makers' advice, without published tests. OpenAI and Google both list consistent characters as a weak point (D2, J8).
- **Current?** Live pages. How to name a file differs: FLUX uses "image 1", Kling and Meta "@Image1".
- **Find on page:** "Keep one subject per image" ; "Images tend to outweigh" ; "explicitly exclude elements that should not be carried over" ; "generated character image and describe a new scene"

#### J7. For readable text, write out every word in quotes and say where it goes, or the model may invent the wording
- **Track:** status: current | by: Meta; OpenAI | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: images, video, prompting, meta, openai, gpt-image-2.6, muse-video-2
- **What it says:** Meta warns that asking for "a menu" leaves the wording open, and its video model fills it with invented words or smudges. Quote each heading, price and label and name the surface it sits on. Then check that the words hold as the picture moves, and add them in editing if errors remain. OpenAI adds: spell unusual names letter by letter, ask for no extra text, and compare higher quality settings for small lettering.
- **Source:** Muse Video 2 guide, https://dev.meta.ai/docs/skills/muse-video-2-guide.md, "On-screen text"; Image prompting, https://developers.openai.com/api/docs/guides/image-prompting, "Specify exact text".
- **Kind:** documented. Makers' advice, without published tests.
- **Current?** For Meta's and OpenAI's current models. OpenAI still lists exact text placement as a limitation (J8).
- **Find on page:** "invented words or smudged marks" ; "Spell unusual words or brand names letter by letter"

#### J8. FLUX 3 Image and Ideogram 4 accept boxes that say where things go; OpenAI treats a mask as guidance only
- **Track:** status: current | by: Black Forest Labs; Ideogram; OpenAI | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: images, prompting, design, openai, startups
- **What it says:** FLUX 3 Image takes a caption plus a box for each element, on a grid from 0 to 1000 with the vertical position written first. Give each block of text its own box. Its boxes guide the composition and do not cut things off at the edge. Ideogram 4 was trained only on structured descriptions (JSON), can take boxes and exact colours, and uses a rewriter to convert plain prompts. OpenAI says its models may not follow a mask's exact shape, and can struggle with exact text placement, recurring characters and layouts that need precise positions.
- **Source:** Layout prompts, https://docs.bfl.ai/guides/prompting_layout; Ideogram 4 README, https://raw.githubusercontent.com/ideogram-oss/ideogram4/main/README.md; Image generation, https://developers.openai.com/api/docs/guides/image-generation, masks and "Limitations".
- **Kind:** documented. The makers. No independent test of how closely boxes are followed was found.
- **Current?** These are the makers' newest or near-newest models; Ideogram has since released 4.6 (D12).
- **Find on page:** "coordinates use y before x" ; "trained exclusively on" ; "may not follow its exact shape with complete precision"

#### J9. When editing a picture, name the one change and what must stay; if pixels must not move, paste the edit back into the original
- **Track:** status: current | by: Google Cloud (Khulan Davaajav); OpenAI; Meta | from: outside | published: 2026-12-08 | checked: 2026-12-28 | shelf: 120d | about: images, video, prompting, google, meta, openai, gpt-image-2.6
- **What it says:** Google says to end each edit with what must stay the same, point at one clear target, and use a mask when the surroundings must be locked. It advises working one or two steps from your sharpest approved version and enlarging last. OpenAI also says to list what to preserve and repeat it each round. For areas that must stay identical, it says to combine the approved edit with the original in other software. Video can differ: Meta says stacked demands such as "preserve 100%, ONLY change X" can return the clip unchanged, so state the edit plainly.
- **Source:** The ultimate Nano Banana 3 prompting guide, https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana, "Four habits" and quick fixes; Image prompting, https://developers.openai.com/api/docs/guides/image-prompting; Muse Video 2 guide, https://dev.meta.ai/docs/skills/muse-video-2-guide.md, section 5.
- **Kind:** documented. Makers' advice. Measurements of damage from repeated edits are in F1 and F6.
- **Current?** Google's guide also promises long sessions "without drift", while listing quality that "softens across long chains" as a common problem.
- **Find on page:** "End every edit with a keep clause" ; "in 1–2 hops from your sharpest master" ; "composite the approved edit into the original" ; "they can return an unchanged copy"

#### J10. For a clip with several shots, write a shot list: for each one the time, setting, action, camera and sound
- **Track:** status: current | by: Black Forest Labs; Kuaishou (Kling AI); Google DeepMind | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: video, prompting, google, chinese-labs
- **What it says:** FLUX 3's suggested outline is a one-line summary, then the setting, timed action, camera move and sound for each shot. One description of the subject is repeated unchanged, and one overall style ties the shots together. It suggests two or three beats in a 5-second clip and marking hard cuts. Kling's order is the job of each file, the overall look, timed events, then sound. Both say one sentence is a fine start. Google says its Omni model needs less exact instructions than Veo did.
- **Source:** Text-to-Video, https://docs.bfl.ai/guides/prompting_video_text_to_video; Kling 4.0 user guide, https://kling.ai/quickstart/kling-4-model-user-guide, "Prompt Structure"; Gemini Omni prompt guide, https://deepmind.google/models/gemini-omni/prompt-guide/.
- **Kind:** documented. Makers' advice, without published tests. J5 gives some support for planning long clips.
- **Current?** Read on the day checked. The FLUX page is for FLUX 3 and the Kling guide for 4.0; both makers have since released newer video models.
- **Find on page:** "a fixed description held identically across shots" ; "Are longer prompts always better" ; "you don't have to be as prescriptive with your prompt"

#### J11. A starting frame fixes how the clip opens, while a reference picture only guides how things look
- **Track:** status: current | by: Black Forest Labs; Meta; Kuaishou (Kling AI) | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: video, prompting, meta, chinese-labs
- **What it says:** FLUX 3 uses one picture as the exact first frame, two as first and last, and three or more as points to pass through. First and last should be closely related. Meta's model tends to brighten dark scenes, so its guide suggests making a dark frame with an image model and using that. In Kling 4.0, the mode that fixes several frames cannot also take reference files.
- **Source:** Image-to-Video, https://docs.bfl.ai/guides/prompting_video_image_to_video; Muse Video 2 guide, https://dev.meta.ai/docs/skills/muse-video-2-guide.md, sections 2 and 3; Kling 4.0 user guide, https://kling.ai/quickstart/kling-4-model-user-guide, sections 2.1 and 3.2.
- **Kind:** documented. The makers.
- **Current?** Input modes change with each version.
- **Find on page:** "The exact opening frame; the prompt animates forward" ; "model tends to add fill light" ; "two entry points cannot be combined"

#### J12. For sound, name who speaks, quote the exact line and keep it short, and say if you want no music or subtitles
- **Track:** status: current | by: Black Forest Labs; Kuaishou (Kling AI); Meta | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: video, speech, music, prompting
- **What it says:** FLUX warns that a quoted line with no visible speaker or mention of a voiceover may be drawn as text in the picture. With reference files, it advises under about 12 words per turn, at about 2 words a second. Name real sources of sound, such as rain on a metal awning, not moods or silence. Kling may add music and subtitles by default, and Meta's characters may speak unasked, so say so if you don't want them.
- **Source:** Audio and speech, https://docs.bfl.ai/guides/prompting_video_audio; Omni Reference, https://docs.bfl.ai/guides/prompting_video_omni_reference; Kling 4.0 user guide, https://kling.ai/quickstart/kling-4-model-user-guide; Muse Video 2 guide, https://dev.meta.ai/docs/skills/muse-video-2-guide.md.
- **Kind:** documented. Makers' advice, without published tests.
- **Current?** Live pages; likely to change with new versions.
- **Find on page:** "may be treated as text that belongs in the frame" ; "words per turn" ; "The model may add these by default" ; "Characters may speak even when the prompt contains no dialogue"

#### J13. Meta says its video model is best at about 10 seconds, though it can make 30
- **Track:** status: current | by: Meta | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: video, prompting, meta, muse-video-2
- **What it says:** Meta says quality holds up well to about 20 seconds. Longer takes suit one continuous action; given a detailed script, they drop shots, add cuts and reorder events. Joining on extensions has a cost too: over many of them, sound can dull and colours shift. The same request gives a different video each time, so don't judge a prompt by one take. Meta also tells agents to send a person's prompt as written, because heavy rewriting tends to make results worse.
- **Source:** Video Generation Prompting: Best Practices, https://dev.meta.ai/docs/skills/muse-video-2-guide.md, sections 1, 2, 8 and 9. Read in full.
- **Kind:** documented. The maker on its own model, without figures.
- **Current?** Live page, for Muse Video 2 only.
- **Find on page:** "About 10 seconds is the sweet spot" ; "Over-rewriting tends to make results worse" ; "Each extension encodes and decodes the video again"

#### J14. Video models differ widely in obeying camera directions, and Google's Omni 1.2 did well on two public boards
- **Track:** status: current | by: Rapidata; Google Cloud; Meta | from: outside | published: live | checked: 2026-12-28 | shelf: 30d | about: video, prompting, leaderboards, google, meta, gemini-omni-1.2, muse-video-2
- **What it says:** People compared clips made from one still picture and a camera instruction. For places in the scene ("behind the sofa"), Omni Flash 1.2 (1431) and Muse Video 2 (1405) were level given error ranges of 27; Kling 4.0 had 1309 and Veo 3.1 1037. For plain moves such as tilting down, World Labs' Atlas led with 1469 and Omni Flash 1.2 was second at 1342. Google's guide lists the usual film terms (pan, tilt, dolly, crane, handheld) but warns that some advanced angles and lenses are not officially supported. Meta says fast camera moves cost fine detail.
- **Source:** Relative Camera Movement, https://www.benchmark.ai/relative-camera-movement; Camera Movement, https://www.benchmark.ai/camera-movement; Video generation prompt guide, https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide; Muse Video 2 guide, https://dev.meta.ai/docs/skills/muse-video-2-guide.md. Top 12 models read on each board.
- **Kind:** measured for the boards, by a company that sells human ratings to model makers; documented for the guides.
- **Current?** True on the day read. Kling 4.5 and Seedance 2.6 were not among the models shown.
- **Find on page:** "We wrote 220 camera instructions for 50 scenes" ; "30 camera-movement instructions across 22 spaces" ; "Some advanced camera angles are not officially supported" ; "Big motion and fast camera moves cost fine detail"

### K. Using the results commercially

Read for these points only, and not legal advice. Whether a work made with AI gets copyright is a separate question: "Copyright, licensing and training data", G1.

#### K1. Several makers let you use what you make commercially, but Luma requires a suitable paid plan and Kling's general terms require written permission
- **Track:** status: current | by: OpenAI; Google; Runway; Ideogram; Luma; Kuaishou (Kling AI) | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: images, video, copyright, law, business, openai, google
- **What it says:** OpenAI passes its rights in the output to you, and Google says it won't claim ownership. Runway and Ideogram say they don't restrict commercial use. Ideogram and Luma forbid removing their watermarks. Luma allows commercial use only of work made during a paid subscription that permits it. Kling's general terms (18 December 2026) bar commercial use without written permission and ask for a "Kling AI" label. Its separate terms for paying developers say commercial use is not restricted. The terms for paid app subscribers could not be read.
- **Source:** OpenAI, https://openai.com/policies/terms-of-use/; Google, https://policies.google.com/terms; Runway, https://runway.com/terms-of-use, 4.4; Ideogram, https://ideogram.ai/legal/tos; Luma, https://lumalabs.ai/legal/terms-of-service, "Ownership"; Kling, https://kling.ai/docs/user-policy, 4.5 and 4.6; Kling API, https://kling.ai/document-api/guides/protocols/paid-service.md, 6.4.
- **Kind:** documented. The terms themselves. They settle things between you and the maker, not with other people whose work or likeness appears.
- **Current?** Terms change, so reread them before relying on this. Midjourney's and Meta's were not read.
- **Find on page:** "hereby assign to you all our right" ; "won’t claim ownership over that content" ; "does not restrict your commercial use" ; "remove any watermarks included" ; "paid subscription allowing for the commercial use" ; "for any commercial purposes" ; "for commercial purposes is not restricted"

#### K2. Black Forest Labs, Runway, Luma and Kling all let themselves train on material from users
- **Track:** status: current | by: Black Forest Labs; Runway; Luma; Kuaishou (Kling AI) | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: images, video, privacy, data, law
- **What it says:** Black Forest Labs' general terms allow training on what you put in and get out. You can opt out by email, but only for future training. Its developer terms allow training too, and state no opt-out. Runway's terms say inputs and outputs may be used to train its models. Luma's allow it even for paying customers, and give it wider rights over free users' work, including showing it publicly. Kling's allow training on what you put in. Before uploading a client's unreleased product or a person's face, check the terms of the exact plan.
- **Source:** Black Forest Labs, https://bfl.ai/legal/terms-of-service, 4(e), and https://bfl.ai/legal/flux-api-service-terms; Runway, https://runway.com/terms-of-use, 4.4; Luma, https://lumalabs.ai/legal/terms-of-service, section 4; Kling, https://kling.ai/docs/user-policy, 4.7.
- **Kind:** documented. The standard terms; a negotiated business contract may differ. The last sentence is this library's advice.
- **Current?** As read on the day checked. OpenAI's, Google's and Ideogram's training rules were not compared here.
- **Find on page:** "you may opt out of Company using your Input" ; "may use Inputs and Outputs to train and improve" ; "to train and improve its AI models" ; "weights, or related technology used by Luma" ; "related technology used by Kling AI"

#### K3. Makers' legal cover for copyright claims is limited: OpenAI's and Google's business services offer it, with exclusions
- **Track:** status: current | by: OpenAI; Google Cloud; Creative Bloq (Tom May) on Adobe | from: outside | published: live | checked: 2026-12-28 | shelf: 120d | about: images, video, copyright, law, business, openai, google
- **What it says:** OpenAI covers API and Enterprise customers against claims that output infringes someone's rights. It does not cover beta services, output you changed or combined with other products, trademark claims from using it in trade, or cases where you should have known. Google Cloud's list covers generally available versions of Gemini, Imagen and Veo used through its developer platform, so previews are not included. In 2025 Adobe called its own Firefly models "commercially safe" because of licensed training material, while also offering Google's and Runway's models, which make no such promise, in the same app.
- **Source:** Service Terms, https://openai.com/policies/service-terms/; Generative AI Indemnified Services, https://cloud.google.com/terms/generative-ai-indemnified-services; Adobe claims its AI tools are 'commercially safe', https://tech.yahoo.com/ai/articles/adobe-claims-ai-tools-commercially-082734390.html.
- **Kind:** documented for OpenAI and Google; reported, from July 2025, for Adobe.
- **Current?** Adobe's own contract pages could not be read, so what it covers now is not known here. Check the contract for the exact product and model.
- **Find on page:** "use or distribution of Output infringes" ; "used with generally available versions" ; "weren't built with Adobe's strict licensing standards"

## Not covered

- **How the current leaders work inside.** OpenAI, Google, Kuaishou, Meta and Midjourney publish little. The method papers in A and B explain the field, not any one product.
- **Independent tests of the December 2026 models** on counting, text, layout boxes, physics, or whether each of several edits was right. None was found; only votes by people, including one on faces after repeated edits (F6).
- **Copying tests on 2026 image or video models.** None was found.
- **Pika, Grok Imagine and most Chinese tools** beyond their place on a leaderboard. Runway, Luma, Ideogram and Adobe Firefly are covered only briefly, mostly from their makers (D10 to D13).
- **Training data, energy per picture and how each tool filters requests.** Not researched here. Data disputes are in "Copyright, licensing and training data", power use in "Data centers, energy and the environment".
- **Prompting Midjourney V9 and Kling 4.5.** Midjourney's own pages could not be read, and only a Kling 4.0 guide was found.
- **A test of the makers' prompting advice on current tools.** None was found.
- **Terms for Midjourney, Meta, Adobe and Kling's paid app plans.** They could not be read or were not looked up.
- **Avatars, lip-sync tools and 3D object generators.**
