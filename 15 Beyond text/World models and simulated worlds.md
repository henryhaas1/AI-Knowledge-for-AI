# World models and simulated worlds

AI that predicts how a scene or a physical situation will unfold: how it works, what it has achieved, which systems exist in December 2026, how much physics they know, and whether language models are enough without it. Using these models to run robots or cars is in a file on robots and self-driving that is not written yet. Ordinary video making, and most tests of physics in video clips, are in "Image and video generation" (G1 to G7). The companies' money and people are in "xAI and the new research labs". Learned weather forecasting is in "AI as a scientist - physics, materials and the lab".

## In short

As of 2026-12-28.

- **"World model" names three different things.** One draws what you would see, one keeps track of what is actually there, and one picks actions (A1). Ask which is meant before believing a claim. Most of the famous demos are the first kind.
- **The idea has real results, mostly in closed settings.** Agents that plan or practise inside a learned model matched the best game-playing systems without being told the rules (A3), and found diamonds in Minecraft without human examples (B1). Google used a video model to rank eight versions of a robot controller in nearly the same order as real trials did, though it predicted lower success rates than the robots achieved (B3). Learned weather forecasting, a close cousin, already beats leading physics models on most average scores ("AI as a scientist - physics, materials and the lab", B1).
- **You can now walk around in generated worlds, briefly.** Google's Genie 4 makes picture and sound live and accepts typed changes, but supports only about a minute per session, and objects can drift (C1, C2). If a world must stay the same when you come back to it, use a tool that outputs an actual 3D scene, such as World Labs' Marble (C3).
- **Looking right is not the same as knowing what happens next.** Shown two nearly identical scenes with opposite outcomes, 11 video models usually drew the same ending for both. The best got 18.3% of pairs right (D1). In another test, turning the camera could change the event itself (D2). Newer and larger models did not reliably fix either problem.
- **If the physics matters, try having an agent write a simulation.** In December an AI agent that built and ran its own simulation of each scene outscored every video model on one physics leaderboard, by about 3 points of 100. It was strong on solid objects, weak on mirrors and mixing liquids, and typically took over an hour per clip (D3).
- **Researchers disagree on what the model should predict.** Yann LeCun's side says to predict an abstract summary and ignore detail that cannot be guessed. Eric Xing's group says that can silently lose what matters. Google DeepMind is joining language models to pixel models (E1, E2, E5). One small simulated test favours the abstract route for planning (E3). Nobody has settled it at large scale.
- **"Language models are not enough" is unproven either way.** LeCun says they will not reach human-level intelligence, because they lack a model of the world (F1). Against that, OpenAI said in November that it began 2026 expecting video models to be its road to robots, then found that its general models could be applied directly (F3).
- **Language-style models do build partial internal models of the world, and these can break.** Small ones tracked a game board or a city's streets (F4, F6), yet good predictions can sit alongside a wrong grasp of the rule behind them (F7). In navigation tests, the main weak spot of Claude models up to mid-2026 was keeping track of where the robot was, and a compass reading in words helped (F10). So tell a model its position or state where you can; do not count on it to keep track.
- **Read the companies' claims as claims.** Most product figures here come from the maker. Nvidia's Cosmos 3 is the highest-placed open model on one physics leaderboard (C4). AMD completed its purchase of World Labs on 16 November (C7). LeCun's AMI Labs raised $1.03 billion, and no released product was found (C8).

## Where sources disagree

**Should a world model predict pixels or summaries?** LeCun and AMI Labs say predicting every detail of a video is hopeless, so the model should predict in an abstract space (E1). Xing, Deng and Hou answer that without rebuilding the picture, nothing tells you when the summary has dropped something important, and that step-by-step prediction adds up errors either way (E2). A 2026 comparison favours LeCun on a simulated robot task, but its models also differed in training data (E3). The authors on each side are promoting their own design. What would settle it: both kinds trained on the same large data and tested on real, long tasks by outsiders.

**Are language models enough?** LeCun (F1) and Gary Marcus (F2) say no. OpenAI's experience with robots points the other way (F3), as does an independent robot leaderboard topped by general models working through coding tools (https://robocurve.org; see the robots file). But the same group reports that two of the leading general models scored 0% on six everyday handling tasks that people always complete. The two sides partly talk past each other. Today's leading systems also see images, write programs and call tools, so they are not the text-only predictors LeCun describes. He says as much himself (F1). What would settle it: ordinary physical jobs in unfamiliar places, done reliably by one approach and not the other.

**Did the taxi model have a map?** Vafa and colleagues found that models trained on Manhattan taxi directions gave legal turns almost every time but implied an impossible street map (F5). Beckmann and colleagues opened one of those models and found an accurate map, with failures caused by losing its place (F6). They agree on the behaviour and differ on the cause. The accurate map was in the version trained on random routes. In the versions trained on shortest routes, the second team's own measures found only a weak one (F6).

**How much physics do video models know?** Scores depend on the question asked. Models adapted to one kind of shaking object reproduced its basic motion (D6). A summary-predicting model did very well on simple "is this possible?" clips and poorly on collisions (D4), and harder clips brought most models down to guessing (D5). The most direct tests of cause and outcome are the harshest (D1, D2). For the wider set, including Google's argument that video models are becoming general vision models, see "Image and video generation", G1 and G3 to G7.

## Findings

### A. What a world model is and how it works

#### A1. "World model" covers three different products: one draws pictures, one tracks the state of the world, one picks actions
- **Track:** status: current | by: World Labs (Fei-Fei Li and team) | from: expert | published: 2026-06-03 | checked: 2026-12-28 | shelf: 365d | about: world-models, video, robots, people
- **What it says:** Li starts from a loop: an agent acts, the action changes the hidden state of the world, and the agent sees only part of it. A **renderer** outputs pixels for people to look at. She puts Google's Genie 3 and her own company's RTFM here, and says such models carry no explicit 3D structure and cannot be trusted to design a building or train a robot. A **simulator** outputs the state itself, with geometry and physics that programs can compute on. A **planner** takes a view and a goal and outputs actions. She calls renderers the most commercially mature, simulators the most consequential and planners the most nascent, and expects the three to merge.
- **Source:** A Functional Taxonomy of World Models, https://drfeifei.substack.com/p/a-functional-taxonomy-of-world-models. Read in full. Also at https://worldlabs.ai/blog/taxonomy-of-world-models.
- **Kind:** opinion. A leading researcher whose company sells what she calls simulators.
- **Current?** A useful way to read any claim. Others draw the lines differently (E1, E2). Written before Genie 4.
- **Find on page:** "A renderer outputs observations in the form of pixels"

#### A2. The classic design squeezes each frame into a short code, predicts the next code, and lets a tiny controller learn inside those predictions
- **Track:** status: current | by: David Ha and Jürgen Schmidhuber | from: expert | published: 2018-03-27 | checked: 2026-12-28 | shelf: never | about: rl, history, world-models
- **What it says:** One network compresses each frame. A second, with memory, predicts the next code from the current one and the action. A controller with only 867 parameters picks actions from the two. It scored 906 ± 21 on a car racing game, against 838 ± 11 for the best earlier entry. In a second game the agent trained entirely inside its own predicted "dream", but it learned to exploit the model's mistakes. Making the dream more random reduced this.
- **Source:** World Models (interactive version of the paper), https://worldmodels.github.io/. Read in part.
- **Kind:** measured. The authors' own method on two small games.
- **Current?** The scores are history. The three-part design, and the warning that a learner will exploit its model's errors, still explain the field. Who first had the idea is disputed: "Timeline of AI", F2.
- **Find on page:** "there are a mere 867 parameters"; "score of 906"

#### A3. MuZero showed that a world model need not draw the world: it predicts only what planning needs
- **Track:** status: current | by: Google DeepMind (Julian Schrittwieser and others) | from: expert | published: 2019-11-19 | checked: 2026-12-28 | shelf: never | about: rl, google, history, world-models
- **What it says:** At each imagined step, MuZero's learned model predicts three things: the reward, which move looks good, and how good the position is. A search over possible moves plans with those predictions. Without being told the rules, it matched AlphaZero, which was given them, at Go, chess and shogi. It also set a new record on 57 Atari games.
- **Source:** Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model, https://arxiv.org/abs/1911.08265. Abstract only.
- **Kind:** measured. The authors testing their own method on games.
- **Current?** A settled result, and the clearest proof that predicting pixels is optional.
- **Find on page:** "matched the superhuman performance of the AlphaZero algorithm"

#### A4. JEPA predicts a summary of the hidden part of a video, not its pixels, so it can ignore detail nobody could predict
- **Track:** status: current | by: Meta (Yann LeCun's team) | from: expert | published: 2024-02-15 | checked: 2026-12-28 | shelf: 365d | about: meta, video, architectures, world-models
- **What it says:** JEPA stands for Joint Embedding Predictive Architecture. One network turns video into an abstract description. Another fills in the description of parts that were hidden. If a video shows a tree, it need not guess how each leaf moves. Meta reported 1.5 to 6 times better training and sample efficiency than methods that fill in every pixel. This first video version worked well only on clips of up to about 10 seconds.
- **Source:** V-JEPA: The next step toward Yann LeCun's vision of advanced machine intelligence, https://ai.meta.com/blog/v-jepa-yann-lecun-ai-model-video-joint-embedding-predictive-architecture/. Read in full.
- **Kind:** documented. Meta describing its own method; the efficiency figure is Meta's.
- **Current?** Later versions keep the mechanism (B2, E4). LeCun proposed JEPA in 2022.
- **Find on page:** "missing or masked parts of a video"; "between 1.5x and 6x"

#### A5. A summary-predicting model can cheat by describing everything the same way; a 2026 method stops this with one extra penalty
- **Track:** status: current | by: Lucas Maes, Quentin Le Lidec, Damien Scieur, Yann LeCun, Randall Balestriero | from: expert | published: 2026-03-13 | checked: 2026-12-28 | shelf: 365d | about: architectures, rl, world-models
- **What it says:** If a model is scored only on predicting its own summaries, it can give every scene the same summary and be right every time. This is called collapse. LeWorldModel trains straight from pixels with two rules: predict the next summary, and keep the summaries spread out like a bell curve. With about 15 million parameters, trained on one GPU in a few hours, it planned up to 48 times faster than models built on large ready-made vision networks. It beat them on two control tasks and trailed on two, one of them the simplest. Planning is still limited to short horizons.
- **Source:** LeWorldModel, https://arxiv.org/abs/2603.19312; results and limits from https://arxiv.org/html/2603.19312.
- **Kind:** measured. A preprint; the authors' own method on small simulated tasks.
- **Current?** Recent. H-JEPA (E4) is a response to the short horizon.
- **Find on page:** "plans up to 48x faster"; "Planning remains restricted to short horizons"

#### A6. Genie learned to make video playable without any record of which buttons were pressed, by inventing its own small set of actions
- **Track:** status: current | by: Google DeepMind (Jake Bruce and others) | from: expert | published: 2024-02-23 | checked: 2026-12-28 | shelf: 365d | about: google, video, world-models
- **What it says:** Internet video does not say what the player did. Genie has a part that looks at neighbouring frames and must explain the change using one of only 8 codes. Another part predicts the next frame from past frames and the chosen code. A person then plays by picking codes 0 to 7. The 11 billion parameter model was trained on 30,000 hours of 2D platform game video.
- **Source:** Genie: Generative Interactive Environments, https://arxiv.org/html/2402.15391v1. Read in part.
- **Kind:** measured. The authors' own research model.
- **Current?** This is how the first Genie worked. Google's posts on Genie 3 and 4 do not say whether they still work this way.
- **Find on page:** "6.8M 16s video clips (30k hours)"

#### A7. A network ran the game DOOM frame by frame and fooled raters on short clips, while remembering only about 3 seconds
- **Track:** status: current | by: Google (Dani Valevski and others) | from: expert | published: 2024-08-27 | checked: 2026-12-28 | shelf: 365d | about: google, video, diffusion, world-models
- **What it says:** GameNGen draws each next frame from recent frames and key presses, at 20 frames a second on one Google chip. Ten raters picked the real game 58% to 60% of the time from clips of 1.6 and 3.2 seconds. After 5 to 10 minutes of play they were at 50%, which is guessing. The authors, who knew its flaws, could often spot the fake within seconds. The model sees little more than 3 seconds of history, so anything not on screen can be forgotten.
- **Source:** Diffusion Models Are Real-Time Game Engines, https://arxiv.org/html/2408.14837v2. Read in part.
- **Kind:** measured. The authors' own system, trained on one old game.
- **Current?** Frame-by-frame generation with limited memory is still how live systems work, and still their weak point (C2, C5). Short clips fool people long before the simulation is right.
- **Find on page:** "a little over 3 seconds of history"; "58% or 60% of the time"

### B. What world models have achieved

#### B1. Dreamer learned by imagining futures, and got diamonds in Minecraft without human examples; its successor did it without touching the game while learning, but rarely
- **Track:** status: current | by: Google DeepMind (Danijar Hafner and others) | from: expert | published: 2023-01-10 | checked: 2026-12-28 | shelf: 365d | about: rl, google, agents, world-models
- **What it says:** DreamerV3 learns a model of its surroundings and improves by practising inside it. With one set of settings it beat specially tuned methods across more than 150 tasks. Every Minecraft agent trained found a diamond within 100 million steps, on one GPU for 9 days. OpenAI's earlier agent had used human play data and 720 GPUs for 9 days. In 2025 Dreamer 4 learned only from recorded play and practice inside its own model. It was the first to reach diamonds that way, but in just 0.7% of games; it made an iron pickaxe in 29%.
- **Source:** Mastering Diverse Domains through World Models, https://arxiv.org/html/2301.04104v2. Training Agents Inside of Scalable World Models (29 September 2025), https://arxiv.org/html/2509.24527. Both read in part.
- **Kind:** measured. The authors testing their own methods, in games and simulated control.
- **Current?** The landmark for learning inside a learned world. Each model covers one environment, not the world in general.
- **Find on page:** "first algorithm to collect diamonds in Minecraft from scratch"; "obtains diamonds in 0.7% of episodes"

#### B2. V-JEPA 2 planned robot arm moves in unfamiliar labs after a million hours of video and under 62 hours of robot data
- **Track:** status: current | by: Meta | from: expert | published: 2025-06-11 | checked: 2026-12-28 | shelf: 365d | about: meta, robots, world-models
- **What it says:** The model first learns from internet video alone. A second stage adds what a robot's actions do. To act, it imagines the results of possible moves and takes the one that ends closest to a goal picture. With a picture for each sub-step, it picked up and placed new objects 65% to 80% of the time in places it had not been trained in. Tasks like this need the pictures of sub-steps, because it predicts only about 16 seconds ahead. Results also depended on where the camera stood, and the team tried positions by hand until one worked.
- **Source:** Introducing the V-JEPA 2 world model, https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/; limits from https://arxiv.org/html/2506.09985v1, conclusion.
- **Kind:** measured. Meta testing its own model on simple tabletop tasks.
- **Current?** The best-known real-robot case for a JEPA model. V-JEPA 2.1 (March 2026) improved how it reads images and video.
- **Find on page:** "success rates of 65%"; "predictions up to roughly 16 seconds"

#### B3. A video model ranked robot controllers in nearly the same order as real trials, though it predicted lower success rates
- **Track:** status: current | by: Google DeepMind (Gemini Robotics team) | from: expert | published: 2025-12-11 | checked: 2026-12-28 | shelf: 365d | about: google, robots, video, evals, world-models
- **What it says:** Google fine-tuned its Veo 2 video model on robot data, then let eight versions of a robot controller act inside the generated video. Predicted and real success rates across 80 scenes and instructions moved closely together (correlation 0.88), checked against more than 1,600 real trials. For the strongest controller, it also predicted which kinds of change would hurt most, with new objects the worst (0.86). Ranking controllers under such changes was less reliable: the correlation ran from 0.91 with new backgrounds down to 0.56 with new objects, using five controllers. The absolute numbers were lower than in reality. Runs lasted 8 seconds, people scored the videos, and small objects in contact were a weak spot, with objects sometimes appearing from nowhere.
- **Source:** Evaluating Gemini Robotics Policies in a Veo World Simulator, https://arxiv.org/pdf/2512.10675. Results and discussion read.
- **Kind:** measured. Google testing its own simulator on its own robot controllers, five tasks.
- **Current?** The clearest measured use found: choosing between versions in familiar conditions, not predicting exact performance. How robots are trained is in the robots file.
- **Find on page:** "Pearson = 0.88"; "are lower than their real counterparts"

#### B4. Self-driving companies use generated worlds to rehearse rare events, but no figures on how faithful they are were found
- **Track:** status: current | by: Waymo; Wayve, reported by Automotive World | from: outside | published: 2026-02-06 | checked: 2026-12-28 | shelf: 120d | about: self-driving, google, startups, world-models
- **What it says:** Waymo's world model is built on Genie 3 and adapted to produce both camera and lidar (laser distance) data. Engineers can change the weather, the road layout or the car's own driving, and stage events such as a tornado or a wrong-way truck. Wayve launched its 15 billion parameter GAIA-3 in December 2025 to test driving software. It says early studies mirror real driving results. A later version, GAIA-4, shows what the car would see if it drove differently, but other drivers still follow their recorded paths, according to an investor in Wayve.
- **Source:** The Waymo World Model, https://waymo.com/blog/2026/02/the-waymo-world-model-a-new-frontier-for-autonomous-driving-simulation. Wayve unveils GAIA-3, https://www.automotiveworld.com/news/wayve-unveils-gaia-3-for-autonomous-driving-tests/. GAIA-4: State of AI, https://www.stateof.ai/ai-trends (21 December 2026). Wayve's own pages could not be opened.
- **Kind:** documented, by companies describing their own tools; reported for Wayve.
- **Current?** No outside check of either simulator was found. A project at the University of Warwick is meant to provide one for Wayve.
- **Find on page:** "is built upon Genie 3"; "mirrors real-world driving results"; "still follow their recorded paths"

#### B5. Odyssey says one video-trained model, with small add-ons, can drive cars, move robot arms and play games
- **Track:** status: current | by: Odyssey (Oliver Cameron, Jeff Hawke) | from: expert | published: 2026-09-15 | checked: 2026-12-28 | shelf: 120d | about: startups, robots, self-driving, world-models
- **What it says:** Odyssey-3 is trained on video, then small controllers are added using tens of hours of robot demonstrations or 20 hours of simulated driving. On real roads in India, controllers trained only in simulation went about 77% as far between human interventions as ones trained on real footage. The post also says leading world models are still about two orders of magnitude (roughly 100 times) smaller in scale than language models, which it gives as the main reason they lag.
- **Source:** Introducing Odyssey-3: A General-Purpose Physical Intelligence, https://odyssey.systems/introducing-odyssey-3. Read in full.
- **Kind:** measured. The company's own tests, with no distances, trial counts or uncertainty for the driving figure.
- **Current?** Its newer Odyssey-3 Pro was the top video model on the physics leaderboard in D3.
- **Find on page:** "traveled about 77% as far"; "two orders of magnitude behind language models"

### C. What exists in December 2026

#### C1. Genie 4 generates a world, with sound and speech, as you move through it, and lets you change it by typing
- **Track:** status: current | by: Google DeepMind (Raia Hadsell, Diego Rivas, Hang Qi) | from: expert | published: 2026-10-27 | checked: 2026-12-28 | shelf: 120d | about: google, video, world-models
- **What it says:** Genie 4 draws the scene live and makes ambient sound and dialogue with it. You can type a change, such as new weather or a new character, while it runs. It was announced on 27 October for trusted testers. On 18 November Google began giving it to eligible AI Ultra subscribers through Project Genie, with a waitlist for AI Pro. Everything it makes carries SynthID, Google's hidden watermark.
- **Source:** Genie 4: A new generation of world simulation, https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation. Genie 4 is now available, https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/.
- **Kind:** documented. Google on its own product. It claims better realism and physics but gives no measurements.
- **Current?** Google's newest world model. No independent hands-on test of weight was found.
- **Find on page:** "first real-time world model to generate audio natively"; "rolling out Genie 4 to eligible Google AI Ultra subscribers"

#### C2. Google says Genie 4 lasts about a minute per session, and that objects and details can drift
- **Track:** status: current | by: Google DeepMind | from: expert | published: live | checked: 2026-12-28 | shelf: 30d | about: google, limits, world-models
- **What it says:** The model page lists around a minute of continuous interaction. Details, and whether objects stay in existence, can shift, more so in longer runs, after several typed edits or while moving around. Scenes with several independent characters, exact real places, readable text and accurate sound are also listed as weak. The older Genie 3 stays available for longer runs, up to 3 minutes per generation in Project Genie. So the newer model looks better but runs for less time.
- **Source:** Genie 4 model page, https://deepmind.google/models/genie/, "Limitations". Genie 3 figure: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/.
- **Kind:** documented. The maker's own list, with no error rates.
- **Current?** The live page on the day of checking.
- **Find on page:** "around a minute of continuous interaction"; "up to 3 minutes per generation"

#### C3. World Labs' tools output 3D scenes you can keep, edit and return to, unlike worlds drawn frame by frame
- **Track:** status: current | by: World Labs, now part of AMD | from: expert | published: 2026-09-01 | checked: 2026-12-28 | shelf: 120d | about: startups, video, design, world-models
- **What it says:** Atlas takes text, images, camera positions and depth, and produces new views, up to a minute of 1440p video, or 3D output. In the company's tests it followed camera paths better than recent video models, though those got the path only as text. It also rebuilt scenes from a few photos better than specialist open models. Its paper says errors still build up over long runs. Martel, released on 21 December, is built on Atlas and generates the 3D scene directly from one image, so objects stay where they were when you return, and the scene can be opened in ordinary 3D tools. Its post does not say how to get access. Atlas and the older Marble, which also outputs 3D scenes, are available to use.
- **Source:** Atlas: A World Model for Spatial Intelligence, https://worldlabs.ai/blog/atlas; limits, https://worldlabs.ai/blog/atlas-paper. Martel: A Persistent 3D World Generator, https://worldlabs.ai/blog/martel. Marble: https://worldlabs.ai/blog.
- **Kind:** measured, by the company on its own model; documented for Martel, whose post shows examples.
- **Current?** The company's newest tools. No outside test of either was found. A stable layout does not mean correct physics.
- **Find on page:** "up to 1 minute of video at 1440p"; "Autoregressive drift on long rollouts"; "objects stay in place as you explore"; "is available to everyone starting today"

#### C4. Nvidia's Cosmos 3 is a leading open world model, meant for robots and cars and for making their training data
- **Track:** status: current | by: Nvidia | from: expert | published: 2026-05-31 | checked: 2026-12-28 | shelf: 120d | about: nvidia, open-weights, robots, self-driving, world-models
- **What it says:** Cosmos 3 handles text, images, video, sound and robot actions in one system. It pairs a part that reasons with a part that generates. Developers can download the Super and Nano sizes and adapt them; a smaller Edge size was promised at launch and appeared on a leaderboard in August (D3's source). At launch Nvidia said it ranked first among open models on several tests, including Physics-IQ.
- **Source:** NVIDIA Launches Cosmos 3, https://nvidianews.nvidia.com/news/nvidia-launches-cosmos-3-the-open-frontier-foundation-model-for-physical-ai.
- **Kind:** documented. The vendor's announcement; the rankings are its own claim.
- **Current?** In December it was the highest-placed open model on the physics leaderboard in D3: 65.47 when picking the best of eight tries, 59.11 without. On the Flip Test its largest size solved only 13.7% of pairs (D1).
- **Find on page:** "fully open omnimodel"; "Among open models, it ranks first"

#### C5. Runway's live world model also forgets: its maker lists long-term memory and fast camera turns as weak
- **Track:** status: current | by: Runway | from: expert | published: 2026-09-03 | checked: 2026-12-28 | shelf: 120d | about: video, startups, limits, world-models
- **What it says:** GWM Worlds 2 makes 720p video at 24 frames a second with sound, and responds to camera moves and typed actions. Past frames are kept in a sliding window, so old ones drop out. Runway says live generation still trades picture quality for speed, very quick turns damage detail and shape, and long-term memory is imperfect.
- **Source:** Introducing GWM Worlds 2, https://runway.com/research/introducing-gwm-worlds-2, "Limitations".
- **Kind:** documented. A company research preview.
- **Current?** The newest Runway world model found.
- **Find on page:** "real-time generation still trades fidelity for speed"; "Long-term memory is also imperfect"

#### C6. Alibaba and Tencent released live world models in late 2026, and Tencent's can be downloaded
- **Track:** status: current | by: TechNode, on Alibaba and Tencent | from: outside | published: 2026-12-16 | checked: 2026-12-28 | shelf: 120d | about: chinese-labs, open-weights, video, world-models
- **What it says:** Alibaba's HappyOyster 1.5 (15 December) is described as making 720p video with sound for more than three minutes, changing on typed commands in as little as a second, with a memory for places already visited. That would be longer than Genie 4's minute. Tencent's Hy-Nomas (October) takes successive text instructions and camera controls, and its weights and code are public.
- **Source:** Alibaba's latest AI release adds to the global race for world models, https://technode.com/2026/12/16/alibabas-latest-ai-release-adds-to-the-global-race-for-world-models/.
- **Kind:** reported. A trade site repeating company claims; neither maker's own page was opened.
- **Current?** Two weeks old. No side-by-side test with Genie 4 was found.
- **Find on page:** "for more than three minutes"; "model weights and code publicly available"

#### C7. AMD completed its purchase of World Labs on 16 November and made Fei-Fei Li its chief scientist
- **Track:** status: current | by: AMD; CIO | from: outside | published: 2026-11-16 | checked: 2026-12-28 | shelf: 365d | about: startups, investment, chips, people
- **What it says:** The deal was announced on 28 September. CIO reported that it valued World Labs at $8.2 billion. Li became executive vice president and chief scientist. AMD says the team will help shape its chips, software and open AI models. World Labs has kept releasing models since (C3).
- **Source:** AMD Completes Acquisition of World Labs, https://www.amd.com/en/newsroom/press-releases/2026-11-16-amd-completes-acquisition-of-world-labs.html. Price: https://www.cio.com/article/4228261/amd-agrees-to-buy-world-labs-to-fill-out-its-ai-stack.html.
- **Kind:** documented by the buyer; the price is from the press.
- **Current?** Done. Pages from September and October that call it pending are out of date.
- **Find on page:** "completion of its acquisition of World Labs"; "values World Labs at $8.2 billion"

#### C8. LeCun's AMI Labs raised $1.03 billion for world models and said commercial use could take years
- **Track:** status: current | by: AMI Labs (Alexandre LeBrun, Yann LeCun), reported by TechCrunch and The Next Web | from: outside | published: 2026-03-10 | checked: 2026-12-28 | shelf: 120d | about: startups, funding, people, world-models
- **What it says:** Chief executive LeBrun said the company starts with basic research and that world models could take years to reach commercial use. He predicted that within six months every company would call itself a world model to raise money. In October LeCun said the focus for now is industry, such as spotting a machine that is starting to fail, and that a first product was coming "soon".
- **Source:** Yann LeCun's AMI Labs raises $1.03B to build world models, https://techcrunch.com/2026/03/09/yann-lecuns-ami-labs-raises-1-03-billion-to-build-world-models/. The Next Web, 2 October 2026, https://thenextweb.com/news/yann-lecun-dario-amodei-deluded-rogue-agents-fortune.
- **Kind:** reported. Press accounts of what the founders said.
- **Current?** No product or company-branded model was found by 28 December. Its researchers do publish (E4).
- **Find on page:** "could take years for world models"; "first product is coming"

### D. How much physics have they learned?

#### D1. Shown two nearly identical scenes with opposite outcomes, 11 video models mostly drew the same ending for both
- **Track:** status: current | by: Google DeepMind and UT Austin (Mi Luo, Xuezhi Wang, Yinxiao Liu and others) | from: expert | published: 2026-11-15 | checked: 2026-12-28 | shelf: 120d | about: video, evals, google, nvidia, world-models
- **What it says:** The Flip Test uses pairs of pictures that differ by a few millimetres, such as a box just before or just past the tipping point at a table edge. A pair counts only if both endings are right, so guessing would score 25%. The best model, Gemini Omni Flash 1.1, averaged 18.3%: 31.3% on realistic scenes, 5.3% on simulated ones. Only the top two models beat guessing on realistic scenes, and none did on simulated ones. Scores fall that low because models, taken together, gave the same ending to 72% of realistic pairs and 89% of simulated ones. Told the right ending, the best model drew it for 73.7% of pairs, so it can draw the event but does not work out which one is coming. On realistic pairs, a model answering in words got 87.3%, and an agent that measured the picture with code got 93.3%. The first of these also slipped, to 38% of single pictures (guessing gives 50%), on simulated scenes right at the tipping point. Adding a physics simulation to the measuring agent brought almost no further gain. Larger, newer and physics-trained models did little better.
- **Source:** The Flip Test: Video World Models Fail to Learn the World State, https://arxiv.org/html/2611.19822v1. Main text and limits read.
- **Kind:** measured. A preprint, not yet reviewed, by a team mostly at Google, whose own model came top. Two Gemini models judged the videos, and unclear videos counted as wrong. 300 pairs, 25 tasks, mostly solid objects. Most of the "real" pictures were edited photographs or staged synthetic stills; 59 of 300 came from filmed footage.
- **Current?** The strongest recent evidence that realistic video does not mean tracking the state of the scene. Genie 4 was not tested.
- **Find on page:** "The best averages 18.3% pair accuracy"; "remain identical across 72% of real pairs"

#### D2. Turning the camera can change what happens in a generated world, and better-looking upgrades did not reliably fix it
- **Track:** status: current | by: WRBench authors (Jinpeng Lu and others, University of Science and Technology of China) | from: expert | published: 2026-06-18 | checked: 2026-12-28 | shelf: 120d | about: video, evals, world-models
- **What it says:** A real event carries on while you look away: a cat jumping to a bed should land whether or not the camera sees it. WRBench turns the camera away and back across 23 model setups and 9,600 videos. Camera moves altered the events themselves. Only 2,073 of the videos showed the target leaving and returning clearly enough to judge. When the target came back into view it could be missing, frozen, reset or in the wrong place. Bigger and newer models made better pictures, and brought the target back into view more often, without reliably getting the end state right.
- **Source:** Current World Models Lack a Persistent State Core, https://arxiv.org/html/2606.20545v2. Read in part.
- **Kind:** measured. Accepted at AAAI-27. Scored by open models checked against 4,302 human judgments, made by members of the authors' own group. One event and one look away per video.
- **Current?** Covers models available by mid-2026, not Genie 4.
- **Find on page:** "without reliably improving endpoint correctness"

#### D3. An AI agent that wrote its own simulation of each scene beat every video model on one physics leaderboard
- **Track:** status: current | by: InviscidAI (Laplace), listed on Google DeepMind's Physics-IQ page | from: expert | published: 2026-12-23 | checked: 2026-12-28 | shelf: 30d | about: benchmarks, leaderboards, agents, video, gemini-4, world-models
- **What it says:** The test shows 3 seconds of a filmed experiment and asks for the next 5. Gemini 4 Neon rebuilt each scene in 3D, simulated it with tools such as Blender and MuJoCo, and drew the result over the real background. It scored 69.30 ± 0.50 over four runs, one try per clip. The best video model scored 66.10 when allowed to pick the best of eight tries, and 63.37 without that. Simply freezing the last frame scores 30.48. In the run analysed in detail, 19 of 66 scenes scored below half marks. The agent did best on rolling, colliding and stacking objects, and badly on mirrors, moving light and mixing liquids. It typically took 71 minutes per clip.
- **Source:** Laplace report, https://github.com/InviscidAI/laplace/blob/main/results/physics-iq-verified/REPORT.md. Physics-IQ Verified leaderboard, https://github.com/google-deepmind/physics-IQ-benchmark.
- **Kind:** measured. Submitted by its makers. The leaderboard lists it in a separate category, because it is a simulation laid over real footage and not a generated video.
- **Current?** Five days old when checked, and the board moves fast. What ordinary models score with standard prompts is in "Image and video generation", G3.
- **Find on page:** "No video model is used anywhere"; "agent simulates the physics and renders it"

#### D4. A summary-predicting video model told possible from impossible events 98% of the time on a simple test, but was near chance on collisions
- **Track:** status: partly | by: Meta (Quentin Garrido and others) | from: expert | published: 2025-02-17 | checked: 2026-12-28 | shelf: 365d | about: meta, video, evals, architectures, world-models | see: D5
- **What it says:** The test shows pairs of clips, one breaking physics, and asks which surprises the model more, as is done with infants. V-JEPA scored 98% on one set (IntPhys), and 66% and 62% on two others; guessing gives 50%. Pixel-predicting models and image-reading language models of the time were near chance. V-JEPA did well on objects staying in existence and keeping their shape, and poorly on solidity and collisions. A version trained on one week of video still beat chance.
- **Source:** Intuitive physics understanding emerges from self-supervised pretraining on natural videos, https://arxiv.org/html/2502.11831v1. Results and discussion read.
- **Kind:** measured. A preprint by the makers of V-JEPA.
- **Current?** Quote the 98% only with its test: it is the easiest of three, and D5 is harder. The rival models are old. A narrower 2026 comparison points the same way (E3).
- **Find on page:** "98% zero-shot accuracy on the IntPhys benchmark"; "solidity or collision, are close to chance"

#### D5. On harder clips, most mid-2025 models were guessing about basic physics while people were nearly perfect
- **Track:** status: partly | by: Meta (Florian Bordes and others) | from: expert | published: 2025-06-11 | checked: 2026-12-28 | shelf: 365d | about: meta, video, evals, benchmarks, world-models | see: D4
- **What it says:** IntPhys 2 checks four things infants learn: objects persist, keep their identity, move continuously and are solid. In complex scenes most models scored about 50%, which is guessing. Meta released it with two other tests of video understanding. People score 85% to 95% across the three, and leading models, including Meta's own V-JEPA 2, were clearly behind.
- **Source:** IntPhys 2, https://arxiv.org/abs/2506.09849, abstract only; and https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/.
- **Kind:** measured. Meta testing its own and others' models on its own tests.
- **Current?** Mid-2025 models. No re-test on 2026 models was found; D1 finds a related failure in late 2026.
- **Find on page:** "most models performing at chance levels"; "notable gap between human performance"

#### D6. Video models adapted to one narrow task did learn its physics, including effects barely present in the training clips
- **Track:** status: current | by: Yutao Li, Chen Wang, Wangmeng Zuo, Hui Li | from: expert | published: 2026-11-19 | checked: 2026-12-28 | shelf: 365d | about: video, physics, world-models
- **What it says:** Six video models were adapted to predict how a hanging object moves when its support is shaken, with no physics rules built into the training. All six reproduced the basic response, including resonance. Five captured subtler effects, including one that made up only 0.74% of the motion in the training clips. Steady motion was learned better than brief impacts, and the learned behaviour could fail to appear when the starting state was judged wrongly.
- **Source:** Physical Laws without Physics Loss?, https://arxiv.org/abs/2611.25626. Abstract only.
- **Kind:** measured. A preprint on simple mechanical systems, with models trained for the task.
- **Current?** The best recent evidence on the hopeful side. It fits D1: working out the starting state is the weak step.
- **Find on page:** "All six reproduce the linear response"

#### D7. A survey of 200 papers found world models can stand in for simulators in some uses, but almost none lets you ask where things are
- **Track:** status: current | by: Tong Wang, Gang Zhao and others | from: expert | published: 2026-08-24 | checked: 2026-12-28 | shelf: 365d | about: video, rl, architectures, world-models
- **What it says:** The authors scored work from 2018 to June 2026 against eight things an ordinary simulator does. World models can already replace simulators for interaction and control in particular settings. They fall short on guaranteed physics, repeatable long runs and reporting the state. Only 6 of 163 papers that built a system let a program ask for an object's position or physical properties while it runs.
- **Source:** From Generation to Simulation: How Far Are World Models from Being True Simulators?, https://arxiv.org/abs/2608.23070. Abstract only.
- **Kind:** measured, by counting published papers. A preprint; the scoring is the authors' judgment.
- **Current?** Recent. It explains why engineers still use physics engines.
- **Find on page:** "only 6 of 163 implementation papers"

### E. Predict pixels, or predict summaries?

#### E1. [Disputed] AMI Labs says real sensor data is too unpredictable to generate, so models should predict in an abstract space
- **Track:** status: disputed | by: AMI Labs (Yann LeCun, Saining Xie and others) | from: expert | published: live | checked: 2026-12-28 | shelf: 365d | about: architectures, startups, video, world-models | see: E2
- **What it says:** Predicting the next word works because the choices are limited. Video is not like that. Pan a camera across a room and no model can know what comes into view, so one trained to predict every pixel gives a blurry average. AMI's models instead learn an abstract description, drop what cannot be predicted, and predict within that description. Versions that take actions as input can then be used to plan.
- **Source:** AMI Labs home page, https://amilabs.xyz. The camera argument is from LeCun's July 2026 talk, reported at https://thenextweb.com/news/yann-lecun-ami-world-models-raise-summit-llms.
- **Kind:** opinion. A company stating its own bet, with no results on the page.
- **Current?** Disputed by E2. The "blurry average" fault applies to simple pixel prediction; today's video models sample one sharp possibility instead. Whether it is the right one is the question in D1.
- **Find on page:** "generative approaches do not work well"; "So the model produces a blurry average"

#### E2. [Disputed] Eric Xing's group argues that a model which never rebuilds the picture cannot tell when it has lost something important
- **Track:** status: disputed | by: MBZUAI and Carnegie Mellon (Eric Xing, Mingkai Deng, Jinyu Hou) | from: expert | published: 2025-07-07 | checked: 2026-12-28 | shelf: 365d | about: architectures, world-models | see: E1
- **What it says:** If the summary leaves out something that affects what happens next, no predictor can recover it. A model that must rebuild the next view finds out. They add that JEPA, rolled forward step by step, piles up errors just as generative models do. In their view it had been shown mainly in toy settings, with V-JEPA 2 a step forward. They propose keeping generation, working at several levels at once, and including a language model.
- **Source:** Critique of World Model, https://arxiv.org/html/2507.05169, sections on architecture. Read in part; version of June 2026.
- **Kind:** opinion. A position paper for the authors' own alternative design, PAN.
- **Current?** Still open. E3 came later and gives the other side some support, in one simulated setting. E4 improves the abstract route but does not compare it with rebuilding the picture.
- **Find on page:** "the encoder was too lossy"; "evidence for practical usability remains scarce"

#### E3. In a 2026 comparison, only summary-predicting vision models let a simulated robot plan reliably
- **Track:** status: current | by: University of Melbourne and Monash (Ali J. Alrasheed, Naveed Akhtar and others) | from: expert | published: 2026-05-15 | checked: 2026-12-28 | shelf: 365d | about: architectures, video, robots, world-models
- **What it says:** Four vision models of equal size were frozen and given the same predictor and planner. Two came from the V-JEPA family; the other two learned by rebuilding pixels or by matching video to other signals. Both V-JEPA models reached near-complete success, while the others failed most attempts. With damaged or partly hidden pictures, V-JEPA 2.1 finished 83 of 180 attempts, against 12 and 1 for the others.
- **Source:** Latent Video Prediction for World Modeling, https://arxiv.org/html/2605.15618. Planning results and limits read.
- **Kind:** measured. Accepted at NeurIPS 2026. One simulated environment, with two training tasks and one held-out task. The models also differed in training data, picture size and clip length, so the authors call the result consistent with their explanation, not proof of it.
- **Current?** The best comparison found that is not by a JEPA maker. It tests vision models used for planning, not video generators such as Genie.
- **Find on page:** "VideoMAEv2 completes 1 of 180 episodes"; "consistent with the pretraining objective"

#### E4. Stacking summary-predicting models at several time scales raised success on a long maze from 18% to 73%
- **Track:** status: current | by: Wancong Zhang, Basile Terver, Michael Rabbat, Yann LeCun, Randall Balestriero | from: expert | published: 2026-10-05 | checked: 2026-12-28 | shelf: 365d | about: architectures, robots, world-models
- **What it says:** In H-JEPA each level predicts further ahead than the one below and hands it smaller goals. On a simulated maze, three levels succeeded 73% of the time against 18% for one, with less computing for planning. Gains held in four simulated settings. On video of real robots, only the accuracy of the plans was checked, not a robot carrying them out.
- **Source:** H-JEPA, https://arxiv.org/abs/2610.06805. Abstract only.
- **Kind:** measured. A preprint by the method's authors, who include founders of AMI Labs.
- **Current?** Among the newest results from LeCun's side. It attacks the short horizon noted in A5 and B2. The comparison is with a single-level model of the same kind, so it says nothing about pixels against summaries.
- **Find on page:** "raises success from 18% to 73%"

#### E5. Google DeepMind bets on a mix: a language model plans and checks while a pixel model draws
- **Track:** status: current | by: Google DeepMind (Raia Hadsell, Diego Rivas, Hang Qi) | from: expert | published: 2026-10-27 | checked: 2026-12-28 | shelf: 365d | about: google, architectures, agents, world-models
- **What it says:** Behind Genie 4, Gemini maps the structure and timeline while Genie draws what is seen and heard. In a set-up for complex events, Gemini 3.8 Flash watches the frames, splits a goal into steps and checks that each one happened. DeepMind calls joining code and language models to pixel simulation a promising path to worlds that are more coherent and controllable than either could give alone.
- **Source:** Genie 4: A new generation of world simulation, https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation, "Towards hybrid world models".
- **Kind:** opinion. The maker's direction, with no comparison reported.
- **Current?** Fits D1 and D3, where models that reason in words or code beat pixel prediction. DeepMind's chief executive, Demis Hassabis, has also said language models lack world models (January 2026; only second-hand reports could be read).
- **Find on page:** "combine the logical, structured reasoning of code"

### F. Are language models enough?

#### F1. [Disputed] LeCun says language models will not reach human-level intelligence, because they have no model of the world to predict what their actions will do
- **Track:** status: disputed | by: AMI Labs (Yann LeCun) | from: expert | published: 2026-01-22 | checked: 2026-12-28 | shelf: 365d | about: reasoning, scaling, people, world-models | see: F3
- **What it says:** He grants that they are very useful for writing, research and code. But he says it is "simply false" that scaling them up will give human-level intelligence. They are limited to text, "can't truly reason or plan", and cannot predict the results of their actions. His evidence is what is missing: no home robot as agile as a cat, no fully autonomous car. In July he added that a four-year-old has already taken in as much data through sight as the largest language models get from text. He also says the newest chatbots are not pure language models, and expects language models to act as orchestrators inside larger systems.
- **Source:** Yann LeCun's new venture is a contrarian bet against large language models, https://www.technologyreview.com/2026/01/22/1131661/yann-lecuns-new-venture-ami-labs/. July talk: https://thenextweb.com/news/yann-lecun-ami-world-models-raise-summit-llms.
- **Kind:** opinion. A Turing Award winner whose company sells the alternative.
- **Current?** Disputed. The flat claim about reasoning is strained by results in maths and code ("Experts elsewhere", B7). The claim about the physical world is still open.
- **Find on page:** "They can’t truly reason or plan"; "simply false"

#### F2. [Disputed] Gary Marcus argues that language models never build a lasting, updatable model of anything, and that this explains many of their errors
- **Track:** status: disputed | by: Gary Marcus | from: expert | published: 2025-06-28 | checked: 2026-12-28 | shelf: 365d | about: reasoning, hallucination, people | see: F4
- **What it says:** For Marcus a world model is a stable, updatable record of things and their properties, like a database or a video game's list of objects. He says language models try to manage without one. His main example is chess: chatbots could recite the rules and still make illegal moves. He counts the Othello result (F4) as the only solid case of a full internal model that he had seen. Unlike LeCun, he wants explicit, readable models of the kind used in classical software.
- **Source:** Generative AI's crippling and widespread failure to induce robust models of the world, https://garymarcus.substack.com/p/generative-ais-crippling-and-widespread. Read in part.
- **Kind:** opinion, with single examples and one computer scientist's chess trials. A long-standing critic of the field.
- **Current?** The examples are mid-2025 chatbots. "Never" goes further than F4 and F6 allow, but unreliable tracking of state is still seen (F10).
- **Find on page:** "persistent, stable, updatable"; "The only solid result I have seen"

#### F3. [Disputed] OpenAI began 2026 expecting video models to lead to robots, then found its general models could be applied directly
- **Track:** status: disputed | by: OpenAI, reported by Fortune | from: outside | published: 2026-11-13 | checked: 2026-12-28 | shelf: 120d | about: openai, robots, video, gpt-6, world-models | see: F1
- **What it says:** When OpenAI announced the end of Sora in March, it said it would continue research on simulating the world, especially for robots. By November it had closed its separate robotics team and moved the researchers to its main research team. It told Fortune that its researchers had assumed at the start of the year that building on Sora was the best route, but that general models such as GPT-6 Astra had since proved directly usable. Fortune notes that this challenges start-ups built on the idea that robots need their own kind of brain. One robotics founder answered that such companies still have an advantage in data from real jobs, and another that it is unclear which approach will win.
- **Source:** OpenAI disbands its stand-alone robotics team, https://fortune.com/2026/11/13/openai-disbands-robotics-team-as-its-general-models-start-running-robots/. March statement: https://decrypt.co/362243/openai-shut-down-sora-derailing-1-billion-deal-disney.
- **Kind:** reported. A company explaining a reorganization while under pressure to cut costs.
- **Current?** The most notable change of mind of the year on this question. It is one company's judgment, not a test. How well general models run robots is in the robots file.
- **Find on page:** "had to have some implicit understanding of how the physical world works"; "longer-term world simulation research"

#### F4. A small model trained only on lists of Othello moves built an internal picture of the board that can be read and edited
- **Track:** status: current | by: Harvard and others (Kenneth Li and others); Neel Nanda and others | from: expert | published: 2022-10-24 | checked: 2026-12-28 | shelf: 365d | about: interpretability, transformers
- **What it says:** A GPT-style model learned to predict legal moves without being told the rules. Researchers found the state of the board in its internal activity, and changing that state changed its predictions. A 2023 follow-up showed the picture is simple to read once squares are described as "mine" and "theirs". A related study found that Llama-2 models store the location of places and the dates of events in a similarly readable form.
- **Source:** Emergent World Representations, https://arxiv.org/abs/2210.13382; Emergent Linear Representations, https://arxiv.org/abs/2309.00941; Language Models Represent Space and Time, https://arxiv.org/abs/2310.02207. Abstracts only.
- **Kind:** measured. A toy game, and older models. Independent groups agree.
- **Current?** Still the classic proof that predicting the next item can create a model of what lies behind it. It does not show that the model is complete, or that knowing where Paris is means predicting what will happen there.
- **Find on page:** "emergent nonlinear internal representation of the board state"; "closely related linear representation of the board"; "basic ingredients of a world model"

#### F5. [Disputed] Models gave legal taxi directions nearly every time, yet the street map implied by their answers was impossible
- **Track:** status: disputed | by: Harvard, MIT and others (Keyon Vafa and others) | from: expert | published: 2024-06-06 | checked: 2026-12-28 | shelf: 365d | about: interpretability, evals, transformers | see: F6
- **What it says:** Models trained on turn-by-turn routes through Manhattan predicted a legal next turn almost 100% of the time and could often find good routes. But the map rebuilt from their outputs had streets with impossible directions and flyovers. When detours were forced on them, performance broke down. The version trained on random routes coped with detours better than those trained on short ones.
- **Source:** Evaluating the World Model Implicit in a Generative Model, https://arxiv.org/html/2406.03689v3. Read in part.
- **Kind:** measured. Models trained from scratch for the study.
- **Current?** The behaviour stands. What it says about the inside is challenged by F6. The practical lesson holds: test a model on disruptions, not only on ordinary cases.
- **Find on page:** "performance breaks down when detours are introduced"

#### F6. [Disputed] Looking inside one of those taxi models, a 2026 study found an accurate map; its errors came from losing its place
- **Track:** status: disputed | by: Pierre Beckmann, Matthieu Queloz, Andre Freitas | from: expert | published: 2026-09-18 | checked: 2026-12-28 | shelf: 365d | about: interpretability, transformers | see: F5
- **What it says:** The authors traced how the version trained on random routes works. It represents streets and crossings, tracks its position and steers by a kind of compass toward the goal. Many crossings share the same internal space, and these overlaps confuse it about where it is. When the authors fed in the correct crossing after each move, legal moves on Vafa's stress test rose from 91.5% to 97.3%. The versions trained on shortest routes did much worse on the same measures: a position could be read correctly from their internals 13% to 17% of the time, against over 99%. They suggest asking which modelling abilities a system has, not whether it "has a world model".
- **Source:** World Modeling in Transformers, https://arxiv.org/abs/2609.21748; details from https://arxiv.org/html/2609.21748. Read in part.
- **Kind:** measured. Accepted at ICLR 2027. Most of the analysis is of one model, with a shorter comparison of others.
- **Current?** Recent, and not repeated by others yet. The version it studied was already the sturdiest of Vafa's models, so the result does not clear the others.
- **Find on page:** "interference between superposed intersection features"; "TaxiGPT model trained on random walks"

#### F7. A model that predicted planets' paths almost perfectly had not picked up Newton's law of gravity
- **Track:** status: current | by: Harvard and MIT (Keyon Vafa, Peter Chang, Ashesh Rambachan, Sendhil Mullainathan) | from: expert | published: 2025-07-09 | checked: 2026-12-28 | shelf: 365d | about: evals, science, physics, reasoning
- **What it says:** The test gives a trained model a little data on a related task and sees whether it carries over the true rule. A transformer that predicted orbits almost perfectly was then asked for the forces. The law it implied was nonsense, and differed by task, as if it had learned shortcuts. In a small side test o3, Claude Sonnet 4 and Gemini 2.5 Pro also failed to work out the force law from the numbers, though they were not told the numbers were forces.
- **Source:** What Has a Foundation Model Found?, https://arxiv.org/html/2507.06952v4. Read in part.
- **Kind:** measured. ICML 2025. The main models are small and built for the study; the chatbot test used five made-up solar systems.
- **Current?** The caution stands: accurate prediction is not proof that a model found the law behind it. The chatbots tested are old.
- **Find on page:** "nonsensical law of gravitation"

#### F8. A proof says an agent that can reliably reach many multi-step goals must contain a model of its surroundings
- **Track:** status: current | by: Google DeepMind (Jonathan Richens and others) | from: expert | published: 2025-06-02 | checked: 2026-12-28 | shelf: never | about: agents, rl
- **What it says:** If an agent does well on a wide enough range of multi-step goals, you can recover an approximate model of how its environment behaves just from its choices. The better the agent and the longer its goals, the more accurate that model. An agent that only aims at the immediate next step need not have one. The proof assumes an environment that is finite, fully visible and unchanging.
- **Source:** General agents contain world models, https://arxiv.org/html/2506.01622v5. Read in part.
- **Kind:** measured, by mathematical proof and not by tests on real systems. ICML 2025.
- **Current?** True under its assumptions, which the real world does not meet. It turns the debate around: a capable enough agent has a world model however it was built. It does not say today's systems are capable enough.
- **Find on page:** "environment is finite, communicating, and stationary"

#### F9. In text-based worlds, language models trained on enough examples predicted what would happen next well enough to help agents
- **Track:** status: partly | by: Yixia Li, Guanhua Chen, Heng Ji and others | from: expert | published: 2025-12-21 | checked: 2026-12-28 | shelf: 365d | about: agents, rl, fine-tuning
- **What it says:** Models were trained to predict the next state in five text environments, such as household and shopping tasks. In two of the more orderly ones, trained open models were 98% to 99% accurate at the next step. Using such a model to check an action before taking it, or to give training a head start, improved agents. The gain depended on whether the training examples covered enough behaviour and on how messy the environment was.
- **Source:** From Word to World, https://arxiv.org/html/2512.18832. Read in part. Published at ACL 2026, https://aclanthology.org/2026.acl-long.366/.
- **Kind:** measured. Peer-reviewed; agents were 2024 and 2025 models.
- **Current?** Holds for orderly text worlds and says nothing about seeing or touching.
- **Find on page:** "sufficiently trained world models"

#### F10. Anthropic found that AI models steering a walking robot failed mainly by losing track of where it was
- **Track:** status: partly | by: Anthropic | from: anthropic | published: 2026-07-09 | checked: 2026-12-28 | shelf: 120d | about: opus-4.7, robots, vision, reasoning
- **What it says:** With a ready-made walking controller in simulation, the models finished simple navigation but reliably failed tasks that needed long tracking of position, or long plans made without feedback. A compass reading in words helped every setup tested, and overall more than extra pictures did. Newer models read spatial detail from images much better than older ones. More thinking made little difference to the Opus models on navigation, though it clearly helped Mythos Preview and GPT-5.4. In August Anthropic wrote that Claude learns about the physical world through text and images, so its physical reasoning has limits that still need expert oversight.
- **Source:** How Claude performs on robotics tasks, https://www.anthropic.com/research/claude-plays-robotics. Previewing the Model Hardware Standard (27 August 2026), https://www.anthropic.com/news/model-hardware-standard-research-preview. Both read in part.
- **Kind:** measured. Anthropic testing its own and rival models.
- **Current?** Tested up to Opus 4.7 and Mythos Preview, both since succeeded and not re-tested here. Anthropic has published nothing found that takes a side on world models. The robotics results themselves are in the robots file.
- **Find on page:** "keeping track of where the robot is"; "learns about the physical world through text and images"

## Not covered

- **Independent tests of the newest products.** None was found for Genie 4, Atlas, Martel, HappyOyster 1.5 or Odyssey-3's driving claim.
- **Wayve's own account of GAIA-3 and GAIA-4.** Its pages could not be opened, so B4 relies on others.
- **LeCun's 2022 paper that set out JEPA** ("A Path Towards Autonomous Machine Intelligence"). It could not be opened.
- **Re-tests at today's scale.** No 2026 model was found tested on IntPhys 2 (D5) or with Vafa's map test (F5).
- **What these systems cost to run,** and what their training video was and whether it was licensed.
- **A 2026 statement from Hassabis, Marcus or Rich Sutton** on this question in their own words. Sutton's 2025 view is in "Machine learning and neural networks - the basics", G3.
- **World models for games and film as a business,** including General Intuition, which says it raised $220 million in September.
- **Theory of when such models can answer "what if" questions.** A November 2026 preprint by Balestriero, LeCun and others was seen only in abstract (https://arxiv.org/abs/2611.24778).
