# Machine learning and neural networks - the basics

What it means for a program to learn from data, how neural networks do it, why that works and how it fails, and the AI that is not a language model: recommenders, forecasting, predictions from tables, classic vision and game-playing. How language models work is in "Transformers, tokens and context windows"; the big training runs are in "Pretraining, data and scaling laws"; the full history is in "Timeline of AI"; what current models get wrong is in "Why models fail"; what goes on inside networks is in "Anthropic interpretability research".

## In short

As of 2026-12-28.

- **What learning is.** A model is a set of adjustable numbers. Training measures how wrong its answers are (the loss) and nudges every number a little in the direction that reduces the error, over and over (A1, A2). A neural network is layers of simple sums with a bend after each layer, which lets it represent almost any pattern, though nothing guarantees training will find it (A3, A5).
- **Where the lesson comes from.** The answers can be labels people wrote, a reward for what an agent did, or the data itself with part hidden (A1, A6, F1). Hiding part of the data is how language models get their start, because it needs no labelling. Many vision models learn in a similar way, from unlabelled or captioned pictures (A6, E4).
- **What it has achieved.** Two 2024 Nobel prizes: the physics prize, and half the chemistry prize for predicting the shape of nearly all 200 million known proteins (B1). A method that, given only the rules, learned chess, shogi and Go well enough to win matches against leading programs in each (F2). Recommendation and fraud-detection systems that run quietly in the background (B2, H3). In a 2024 survey of UK finance, the most used kind of model was not a language model but boosted decision trees, at 32% of uses (B2).
- **The one test that counts is data the model has never seen, of the kind it will really meet.** Fitting the training data proves little (A7). Test information leaking into training has been found in papers across 30 fields (D1), and scores usually drop when the hospital, year or population changes (D2). Before trusting a number, ask how the test data was kept apart and whether it resembles your case.
- **Ask what it was compared with.** New methods often win against badly tuned or badly chosen old ones, and the win shrinks or vanishes in a fair comparison. This has been shown for recommenders (H2), forecasting (H7) and one use of table models (H11).
- **Better than any human on average does not mean safe from tricks.** Go programs far above human level lose to simple planned attacks, and image classifiers can be fooled by changes too small to see. Research from 2024 found no complete fix for either (D4, F3).
- **Why huge networks work on new data is still argued over.** They can memorize pure noise, yet usually learn real patterns (C1). One camp says older theory covers this, another that a proper theory is only now forming (C5, C6).
- **"Close together" in an embedding is a hint, not a fact.** Embeddings turn items into lists of numbers so that similar things sit near each other (E1). For some simple models the usual closeness score has been proved arbitrary, and the authors expect similar trouble in deep ones (E3), so check it against examples you have judged yourself.
- **What changed in 2026: ready-made models for tables and forecasts.** They predict on your data with no training. On tables of up to about 100,000 rows they now lead the main benchmarks, though not clearly when they must predict for a group they have never seen, and the strongest claims come from the makers (H9, H10). In forecasting, outside tests are mixed: ready-made models win on some data and are level with or behind good classical methods on other data (H6). Try one beside a tuned older method on your own data. Check the licence first: the downloadable weights of TabPFN-3.5 and TimesFM-3 may not be used commercially without a paid route (H5, H9).
- **The biggest open argument is whether imitating people is enough.** Rich Sutton says real intelligence must learn from its own experience. Dario Amodei says scale with good data and goals is still working (G3, G4).

## Where sources disagree

**Does deep learning need a new theory?** Chiyuan Zhang and colleagues showed in 2016 that networks can memorize random labels, and said the usual explanations of why they generalize fall short (C1). Andrew Gordon Wilson says the same puzzles appear in much simpler models and that existing frameworks describe them (C5). Fourteen theorists say a real theory is emerging but is not here yet (C6). Nobody disputes the experiments; the argument is over what counts as an explanation. A theory that predicts, before training, how well a large network will do on new data would settle it.

**How much worse were image models on fresh pictures?** Benjamin Recht's team rebuilt the ImageNet test and saw drops of 11 to 14 points, which they blamed on slightly harder images. Logan Engstrom's team traced most of the drop to a statistical flaw in how the new images were chosen, leaving about 3.6 points unexplained (D3). Both accept that some drop is real.

**Are all good models converging on one picture of the world?** Minyoung Huh's team at MIT says yes, as models grow. Fabian Gröger's team at EPFL says much of the apparent agreement comes from how it was measured, and only agreement about near neighbours survives. A chess study finds strong agreement, but in one game with clear right answers (all in E5). Repeating the chess-style tests with the corrected measure, in a messier field, would help.

**Do language-model embeddings hit a hard limit in search?** Google DeepMind researchers say one list of numbers per document cannot represent every combination of relevant documents. Microsoft researchers say the failures seen in practice come mostly from unfamiliar material and a mismatch over what "relevant" means (E6).

**Have ready-made models beaten boosted trees on tables?** Prior Labs says its model leads every benchmark it reports (H9). Its own numbers still show tuned conventional networks ahead on large, grouped and time-ordered data, and an independent test on customer-loss data found a clear lead on two of five datasets (H10, H11). An outside benchmark run with no authors from the companies involved would settle it.

**Build in human knowledge, or let computation find it?** Sutton says general methods that use more computation win in the end (G1). Rodney Brooks says the human effort only moved, into designing networks and data (G2).

**Imitation or experience?** Sutton and David Silver expect agents that learn from their own experience to overtake language models (G3). Dwarkesh Patel and Andrej Karpathy see imitation as a workable starting point, and Amodei doubts the missing abilities are real barriers (G4). A system that keeps learning on the job, built either way, would be the evidence. See also "Post-training - RLHF, constitutional AI and reinforcement learning" and "New architectures and continual learning".

## Findings

### A. How learning from data works

#### A1. Learning means getting measurably better at a task from data, and the main kinds differ in what the data supplies
- **Track:** status: current | by: Ian Goodfellow, Yoshua Bengio and Aaron Courville (MIT Press textbook) | from: expert | published: 2016 | checked: 2026-12-28 | shelf: never | about: machine-learning
- **What it says:** The book uses Tom Mitchell's 1997 definition: a program learns if its performance on a task, by some measure, improves with experience. In supervised learning each example comes with the right answer, such as the species of a flower. In unsupervised learning there are no answers and the program looks for structure, for instance by grouping similar items. In reinforcement learning the program acts, and its actions change what it sees next. The authors stress that the lines are blurred and that many methods can be used either way.
- **Source:** Deep Learning, chapter 5, https://www.deeplearningbook.org/contents/ml.html, sections 5.1 to 5.1.3. Sections read.
- **Kind:** documented. A standard textbook.
- **Current?** Definitions still in use. "Self-supervised" (A6) is now the common name for a kind the book treats as unsupervised.
- **Find on page:** "algorithms interact with an environment"

#### A2. Training repeats one loop: measure the error, find which way each number should move, take a small step
- **Track:** status: current | by: Google (Machine Learning Crash Course) | from: outside | published: live | checked: 2026-12-28 | shelf: never | about: machine-learning
- **What it says:** The model starts with random numbers (weights). The loss is a single score for how wrong it is, for example the average squared gap between predicted and real fuel economy. Gradient descent works out which direction lowers the loss, moves each weight a little that way, and repeats until it stops improving. The size of the step, the learning rate, is chosen by a person: too small and training crawls, too large and it bounces around and never settles. For a simple straight-line model this always finds the best answer. Neural networks carry no such guarantee.
- **Source:** Linear regression: Gradient descent, https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent; Hyperparameters, https://developers.google.com/machine-learning/crash-course/linear-regression/hyperparameters. Read in full. The last sentence is standard background, not from these pages (see A5).
- **Kind:** documented. Teaching material.
- **Current?** The basic loop behind all neural network training.
- **Find on page:** "iteratively finds the weights and bias"; "the model never converges"

#### A3. A neural network is layers of weighted sums with a simple bend after each one, and without the bend extra layers add nothing
- **Track:** status: current | by: Google (Machine Learning Crash Course) | from: outside | published: live | checked: 2026-12-28 | shelf: never | about: neural-networks
- **What it says:** Each node ("neuron") multiplies its inputs by weights, adds them up and adds a constant. Stacking such sums still gives only a straight-line relationship. Passing each result through a non-straight function changes that. The common one, ReLU, just turns negative numbers into zero. Each layer can then build a more complex pattern out of the one below. The weights and constants are the model's parameters: a toy network with three inputs, four hidden nodes and one output has 21.
- **Source:** Neural networks: Nodes and hidden layers, https://developers.google.com/machine-learning/crash-course/neural-networks/nodes-hidden-layers; Activation functions, https://developers.google.com/machine-learning/crash-course/neural-networks/activation-functions. Read in full.
- **Kind:** documented. Teaching material.
- **Current?** Holds for every network in this file, from 21 parameters to trillions.
- **Find on page:** "this neural network has 21"; "Stacking nonlinearities on nonlinearities"

#### A4. Backpropagation only works out which way each weight should move; a separate method does the learning
- **Track:** status: current | by: Ian Goodfellow, Yoshua Bengio and Aaron Courville (MIT Press textbook) | from: expert | published: 2016 | checked: 2026-12-28 | shelf: never | about: neural-networks
- **What it says:** An input passes forward through the layers and produces an error. Backpropagation then works backwards from the error, using the chain rule of calculus, to find cheaply how much each weight contributed. The word is often used for the whole learning process. The book says that is a mistake: it is only the calculation of the gradient, and another method such as gradient descent uses the result to learn.
- **Source:** Deep Learning, chapter 6, https://www.deeplearningbook.org/contents/mlp.html, section 6.5. Section read.
- **Kind:** documented. A standard textbook.
- **Current?** Still how neural networks are trained.
- **Find on page:** "refers only to the method for computing the gradient"

#### A5. A big enough network can represent almost any pattern, but nothing guarantees training will find it, and no method is best at everything
- **Track:** status: current | by: Ian Goodfellow, Yoshua Bengio and Aaron Courville (MIT Press textbook) | from: expert | published: 2016 | checked: 2026-12-28 | shelf: never | about: neural-networks, math
- **What it says:** The universal approximation theorem says a large enough network can come as close as you like to a very wide class of functions. It does not say how large that is, whether training will find the right weights, or whether the result will work on new cases. The "no free lunch" theorem adds that, averaged over every possible problem, no learning method beats any other. Every method works because its built-in assumptions suit some kinds of data.
- **Source:** Deep Learning, section 6.4.1, https://www.deeplearningbook.org/contents/mlp.html, and section 5.2.1, https://www.deeplearningbook.org/contents/ml.html. Sections read.
- **Kind:** documented. Textbook statement of mathematical theorems.
- **Current?** Theorems do not expire.
- **Find on page:** "are not guaranteed, however, that the training algorithm"; "no free lunch theorem"

#### A6. Hiding part of the data and predicting it gives a model endless practice questions without human labels
- **Track:** status: current | by: Meta | from: expert | published: 2021-03-04 | checked: 2026-12-28 | shelf: 365d | about: machine-learning, pretraining, data
- **What it says:** This is self-supervised learning: hide a word, a patch of a picture or the next video frame, and train the model to fill it in from the rest. The data supplies its own answers, so far more of it can be used than people could ever label. A model trained this way can then be adapted to a specific job with fewer labelled examples. Language models are the best-known case: they learn to estimate which piece of text belongs in a gap or comes next.
- **Source:** Self-supervised learning: The dark matter of intelligence, https://ai.meta.com/blog/self-supervised-learning-the-dark-matter-of-intelligence/, opening sections read; Introduction to Large Language Models, https://developers.google.com/machine-learning/crash-course/llm, opening read.
- **Kind:** documented. A lab explaining and promoting its research direction; the basic description is not disputed.
- **Current?** The idea is now standard. The training runs themselves are in "Pretraining, data and scaling laws".
- **Find on page:** "obtains supervisory signals from the data itself"; "estimates the probability of a token"

#### A7. A model that fits its training data too closely fails on new cases, so it must be tested on data kept aside
- **Track:** status: current | by: Google (Machine Learning Crash Course) | from: outside | published: live | checked: 2026-12-28 | shelf: never | about: machine-learning, evals
- **What it says:** Overfitting means memorizing the training set so closely that predictions on new data go wrong. The sign is that error on the training data keeps falling while error on held-out data starts to rise. Usual causes are training data that does not represent real life and a model that is too complex. Doing well on new data also assumes that the examples are independent and that the world stays the same. The page's own example of a broken assumption is viewers' tastes, which keep changing.
- **Source:** Overfitting, https://developers.google.com/machine-learning/crash-course/overfitting/overfitting. Read in full.
- **Kind:** documented. Teaching material.
- **Current?** Still standard practice. "Too complex" needs care with very large networks (C2).
- **Find on page:** "training set so closely that the model fails"

#### A8. Adam, the standard recipe for taking training steps, had a flawed proof and was used anyway; Muon is now a serious rival
- **Track:** status: current | by: Google (Sashank Reddi, Satyen Kale, Sanjiv Kumar); Moonshot AI; DeepSeek | from: expert | published: 2019-04-19 | checked: 2026-12-28 | shelf: 365d | about: neural-networks, pretraining, deepseek
- **What it says:** An optimizer is the rule that turns gradients into weight changes. Adam (2014) adjusts each weight's step using its recent gradients. Reddi's team found a simple problem on which Adam never reaches the best answer, and the error in its original proof. It stayed in wide use because it works in practice. Moonshot reported in 2025 that a newer method, Muon, needed about half the computation of AdamW, Adam's common variant. DeepSeek lists Muon among the main upgrades in its V4 models of 2026. The win depends on what you count: in a test on small models Muon was better for the same amount of data. For the same training time it was still about 20% better on images but 3 to 7% worse on language, because its steps were slower. The authors say this does not settle the ranking for large models.
- **Source:** On the Convergence of Adam and Beyond, https://arxiv.org/abs/1904.09237; Adam, https://arxiv.org/abs/1412.6980; Muon is Scalable for LLM Training, https://arxiv.org/abs/2502.16982; DeepSeek-V4, https://arxiv.org/abs/2606.19348; When Does Muon Actually Win?, https://arxiv.org/abs/2610.21555. Abstracts only.
- **Kind:** measured. A mathematical counterexample; the Muon claims are labs reporting on their own training.
- **Current?** The counterexample stands. Closed labs mostly do not publish which optimizer they use. A November 2026 preprint adds that Muon's lead can turn into a loss after fine-tuning (https://arxiv.org/abs/2611.03633, abstract).
- **Find on page:** "Adam does not converge to the optimal solution"; "computational efficiency compared to AdamW"; "Muon optimizer for faster convergence"; "while AdamW is better by 3.38"

### B. What it has achieved and where it runs

#### B1. Neural networks and an AI that predicts protein shapes won two Nobel prizes in 2024
- **Track:** status: history | by: Royal Swedish Academy of Sciences | from: outside | published: 2024-10-08 | checked: 2026-12-28 | shelf: never | about: neural-networks, biology, history, science
- **What it says:** The physics prize went to John Hopfield and Geoffrey Hinton for work from the 1980s onward that made learning with artificial neural networks possible. Half the chemistry prize went to Demis Hassabis and John Jumper of Google DeepMind for AlphaFold2 (2020). It predicts a protein's structure from its sequence, a problem open for 50 years, and has been applied to virtually all of the 200 million known proteins. By then more than two million people had used it. The other half went to David Baker for designing new proteins.
- **Source:** Physics press release, https://www.nobelprize.org/prizes/physics/2024/press-release/; Chemistry press release, https://www.nobelprize.org/prizes/chemistry/2024/press-release/ (9 October 2024). Read in full.
- **Kind:** documented. The prize-giver's own account.
- **Current?** A record. What has followed is in "Biology and drug discovery".
- **Find on page:** "enable machine learning with artificial neural networks"; "virtually all the 200 million proteins"

#### B2. In UK finance in 2024, boosted decision trees were the most used kind of AI, well ahead of the transformers behind chatbots
- **Track:** status: partly | by: Bank of England and Financial Conduct Authority | from: outside | published: 2024-11-21 | checked: 2026-12-28 | shelf: 365d | about: machine-learning, finance, adoption
- **What it says:** 118 firms described how they use AI. Gradient boosting, which adds up many small decision trees, each correcting the last, made up 32% of all reported uses. Transformer-based models came second at 10%, followed by random forests and single decision trees. A separate question put foundation models, large general-purpose models such as the ones behind chatbots, at 17% of uses. The most common purposes were improving internal processes, cybersecurity and fraud detection.
- **Source:** Artificial intelligence in UK financial services 2024, https://www.bankofengland.co.uk/report/2024/artificial-intelligence-in-uk-financial-services-2024. Relevant sections read.
- **Kind:** reported. Firms describing themselves, one country and one industry. The 10% and 17% come from different questions and do not fit neatly together.
- **Current?** Two years old, and the share of language models has very likely grown since. Whether there is a newer edition was not checked.
- **Find on page:** "gradient boosting models are by far the most popular"

#### B3. In 2012 a neural network won the main image-recognition contest with 15.3% error against the runner-up's 26.2%, and deep learning took off
- **Track:** status: history | by: University of Toronto (Alex Krizhevsky, Ilya Sutskever, Geoffrey Hinton) | from: expert | published: 2012 | checked: 2026-12-28 | shelf: never | about: vision, history, neural-networks
- **What it says:** The contest, ImageNet, asked programs to name the object in a photo from 1,000 kinds, with five guesses. The second-best entry used hand-designed features. The winner was a convolutional network, which slides the same small filters across the whole picture, trained on graphics chips. In 2015 Microsoft's residual networks, whose layers learn a correction to their input, reached 3.57% by combining several networks of up to 152 layers. In 2020 Google showed that a transformer reading an image as a row of patches could match the best convolutional networks if first trained on a great deal of data.
- **Source:** ImageNet Classification with Deep Convolutional Neural Networks, https://proceedings.neurips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf, read in part; Deep Residual Learning, https://arxiv.org/abs/1512.03385, abstract; An Image is Worth 16x16 Words, https://arxiv.org/abs/2010.11929, abstract.
- **Kind:** measured. Contest results and labs testing their own designs.
- **Current?** A record. Residual connections are also used in transformers. Today's image reading is in "Seeing - images, documents and screens".
- **Find on page:** "winning top-5 test error rate of 15.3%"; "3.57% error on the ImageNet test set"; "reliance on CNNs is not necessary"

### C. Why networks work on data they have not seen

#### C1. Networks can memorize completely random labels, so size and standard safeguards do not explain why they work on real data
- **Track:** status: disputed | by: Chiyuan Zhang, Samy Bengio, Moritz Hardt, Benjamin Recht, Oriol Vinyals (MIT, Google, UC Berkeley) | from: expert | published: 2016-11-10 | checked: 2026-12-28 | shelf: 365d | about: neural-networks, machine-learning | see: C5
- **What it says:** The best image networks of the day easily learned a training set whose labels had been shuffled, and even pictures replaced by noise. The usual measures against overfitting did not stop them. Yet the same networks do well on real data. So "the model is too small to memorize" and "we stopped it memorizing" both fail as explanations. In 2019 Vaishnavh Nagarajan and Zico Kolter showed that a common family of mathematical guarantees can even get worse as training data grows.
- **Source:** Understanding deep learning requires rethinking generalization, https://arxiv.org/abs/1611.03530; Uniform convergence may be unable to explain generalization in deep learning, https://arxiv.org/abs/1902.04742. Abstracts only.
- **Kind:** measured. Experiments, peer-reviewed.
- **Current?** The experiment is accepted. What it means for theory is disputed (C5).
- **Find on page:** "easily fit a random labeling of the training data"; "with the training dataset size"

#### C2. Making a model bigger can first hurt and then help again, so the textbook rule "too big means overfit" is only half the story
- **Track:** status: current | by: Preetum Nakkiran and others (Harvard, OpenAI) | from: expert | published: 2019-12-04 | checked: 2026-12-28 | shelf: 365d | about: neural-networks, machine-learning
- **What it says:** The old picture is a U: small models miss the pattern, large ones memorize. Mikhail Belkin and colleagues (2018) found that past the size where a model can fit its training data exactly, results on new data improve again. Nakkiran's team showed this "double descent" across modern networks, both as models grow and as training runs longer. They also found settings where even four times more training data made results worse.
- **Source:** Deep Double Descent, https://arxiv.org/abs/1912.02292; Reconciling modern machine learning practice and the bias-variance trade-off, https://arxiv.org/abs/1812.11118. Abstracts only.
- **Kind:** measured. Experiments on chosen models and datasets.
- **Current?** It extends the textbook curve. The cases where more data hurts are narrow ones.
- **Find on page:** "performance first gets worse and then gets better"; "textbook U-shaped bias-variance trade-off curve"

#### C3. A small network can memorize first and learn the real rule much later; this "grokking" is gradual inside and can be tuned away
- **Track:** status: current | by: OpenAI (Alethea Power and others); Neel Nanda, Lawrence Chan, Jacob Steinhardt and others; Mingyue Xu, Gal Vardi, Itay Safran | from: expert | published: 2022-01-06 | checked: 2026-12-28 | shelf: 365d | about: neural-networks, interpretability
- **What it says:** Small networks learning arithmetic-like tasks went from chance to perfect on new cases long after they had memorized the training set. Nanda's team took one apart and found that it had learned to do clock-style addition by turning around a circle. The skill had been building steadily while the memorized answers were later cleared out, so the sudden jump was only on the surface. A 2026 paper proved the same delay in a simple linear model and showed that changing the training settings can lengthen or remove it.
- **Source:** Grokking, https://arxiv.org/abs/2201.02177; Progress measures for grokking via mechanistic interpretability, https://arxiv.org/abs/2301.05217; To Grok Grokking, https://arxiv.org/abs/2601.19791 (ICML 2026). Abstracts only.
- **Kind:** measured. Small models on small tasks; the 2026 proof covers only the linear case.
- **Current?** Holds for toy settings. Do not assume large models learn this way.
- **Find on page:** "well past the point of overfitting"; "gradual amplification of structured mechanisms"; "grokking is not an inherent failure mode"

#### C4. GPT-style models can hold about 3.6 bits of training data per parameter, and start to generalize when that fills up
- **Track:** status: current | by: John X. Morris and others (Meta, Google DeepMind, Cornell, NVIDIA) | from: expert | published: 2025-05-30 | checked: 2026-12-28 | shelf: 365d | about: neural-networks, data, pretraining, privacy
- **What it says:** The authors separated two things a model can know: facts about its particular training set, and the general pattern behind it. With nothing general to learn, models stored about 3.6 bits per parameter. As the training set grew, models memorized until full. After that, memorizing of particular examples went down and general learning took over.
- **Source:** How much do language models memorize?, https://arxiv.org/abs/2505.24832. Abstract only.
- **Kind:** measured. Hundreds of models from 500,000 to 1.5 billion parameters, far smaller than frontier models.
- **Current?** Not tested at frontier size. It is an average, so it does not mean that no single passage is memorized word for word.
- **Find on page:** "approximately 3.6 bits per parameter"

#### C5. Andrew Gordon Wilson argues that deep learning's success on new data is neither mysterious nor special
- **Track:** status: disputed | by: New York University (Andrew Gordon Wilson) | from: expert | published: 2025-03-03 | checked: 2026-12-28 | shelf: 365d | about: neural-networks, machine-learning | see: C1
- **What it says:** Double descent and harmless memorizing also show up in much simpler models, and existing mathematical frameworks describe them. His explanation is a soft preference: let the model be very flexible, but lean toward the simplest answer that fits. He says the opposite view is still mainstream. He grants that some things do set neural networks apart, such as learning their own way of representing data and working across very different kinds of it.
- **Source:** Deep Learning is Not So Mysterious or Different, https://arxiv.org/html/2503.02113 (ICML 2025). Read in part.
- **Kind:** opinion. A position paper by one researcher, with demonstrations.
- **Current?** A live argument about interpretation, not about the experiments.
- **Find on page:** "soft inductive biases as a key unifying principle"

#### C6. Fourteen theorists say a real science of deep learning is emerging, and concede it is not here yet
- **Track:** status: current | by: Jamie Simon, Daniel Kunin and 12 others | from: expert | published: 2026-04-23 | checked: 2026-12-28 | shelf: 365d | about: neural-networks, machine-learning, interpretability
- **What it says:** They propose "learning mechanics", a theory of how training unfolds that makes testable predictions about overall behaviour, much as physics describes a gas without following each molecule. Their evidence is five lines of work, including simple cases that can be solved exactly and regular laws that hold across systems. They admit that networks are still trained by trial and error and that theory plays little part in daily practice.
- **Source:** There Will Be a Scientific Theory of Deep Learning, https://arxiv.org/abs/2604.21691, abstract; introduction and section 4 of the first version, https://arxiv.org/html/2604.21691v1, read in part. The comparison with a gas is this file's, not a quotation.
- **Kind:** opinion. A preprint by people who work on such theory.
- **Current?** A forecast about a research field, eight months old.
- **Find on page:** "a scientific theory of deep learning is emerging"; "This is far from a universal view"

#### C7. In tiny networks, memorizing meant storing whole examples, and results on new data got worse before the switch to general features
- **Track:** status: current | by: Anthropic (Tom Henighan, Chris Olah and others; Adam Jermyn) | from: anthropic | published: 2023-01-05 | checked: 2026-12-28 | shelf: 365d | about: neural-networks, machine-learning, interpretability
- **What it says:** This offers one possible mechanism for the "double descent" in C2. Given little data, a very small network stored each training example whole, packing in more of them than it had dimensions. Given a lot, it stored the general features behind the data instead. In between, error on new data rose and then fell. In one setup, a much stronger penalty on large weights removed the bump. In July 2023 the team reported that the confusing middle stage was an artifact of poor training in so small a model. Better-trained versions kept memorizing up to far larger datasets, moving from single examples to clusters of similar ones.
- **Source:** Superposition, Memorization, and Double Descent, https://transformer-circuits.pub/2023/toy-double-descent/index.html, main text read; Circuits Updates, July 2023, https://transformer-circuits.pub/2023/july-update/index.html, "Finite Data Intermediate Regime", section read.
- **Kind:** measured. Toy models on made-up data, which the authors call a very preliminary study. Two outside researchers repeated the main results.
- **Current?** The authors did not know whether it carries over to real models. C4 has later evidence on how larger models memorize.
- **Find on page:** "removes the bump entirely"; "an artifact produced by optimization failure"

### D. How it goes wrong

#### D1. Test information leaking into training has undermined published results in at least 30 fields
- **Track:** status: current | by: Princeton (Sayash Kapoor, Arvind Narayanan) | from: expert | published: live | checked: 2026-12-28 | shelf: 365d | about: machine-learning, science, evals
- **What it says:** Leakage means the model gets a look, directly or not, at information it would not have in real use. The authors' running list stands at 41 papers from 30 fields, which between them found errors affecting 648 papers. In their own test case, predicting civil wars, every paper claiming that complex models beat a decades-old simple method failed to reproduce once leakage was fixed. None of the errors in those civil-war papers could have been spotted by reading them.
- **Source:** Leakage and the Reproducibility Crisis in ML-based Science, https://reproducible.cs.princeton.edu/, read in part; 2022 preprint, https://arxiv.org/abs/2207.07048, abstract, which counted 17 fields and 329 papers.
- **Kind:** measured. A survey of published error reports plus one field re-run by the authors.
- **Current?** The page is updated as cases are found. It counts known cases, so it is not a rate.
- **Find on page:** "collectively affecting 648 papers"; "fail to reproduce due to data leakage"

#### D2. Accuracy falls when the real world differs from the training data, and this still holds for 2026 table models
- **Track:** status: current | by: Stanford and others (Pang Wei Koh, Shiori Sagawa, Percy Liang and others); Daniel Vela and others; Malena Loza, Felipe Grijalva and others | from: expert | published: 2020-12-14 | checked: 2026-12-28 | shelf: 365d | about: machine-learning, evals, medicine
- **What it says:** WILDS gathered 10 real cases, such as tumour images from new hospitals and satellite photos from new years. In every one, models did substantially worse outside their training conditions, and methods built to fix this left a gap. A 2022 study found models getting worse with time in 91% of 128 combinations of model and dataset. In July 2026 all nine ready-made table models tested did worse when the population changed, with gaps of 0.003 to 0.060 in score depending on the kind of change.
- **Source:** WILDS, https://arxiv.org/abs/2012.07421, abstract; Temporal quality degradation in AI models, https://pmc.ncbi.nlm.nih.gov/articles/PMC9270447, read in part; Empirical Evaluation of Out-Of-Distribution Performance of Tabular Foundation Models, https://arxiv.org/abs/2607.26000, abstract.
- **Kind:** measured. Three academic studies; the newest is a preprint on three datasets.
- **Current?** Holds. Plan to re-test any deployed model on recent data.
- **Find on page:** "substantially lower out-of-distribution than in-distribution performance"; "temporal model degradation in 91%"; "degrade systematically under distribution shift"

#### D3. Image models lost 11 to 14 points on a rebuilt test set, but most of that was later traced to how the new set was made
- **Track:** status: partly | by: UC Berkeley (Benjamin Recht and others); MIT (Logan Engstrom, Andrew Ilyas, Aleksander Madry and others) | from: expert | published: 2019-02-13 | checked: 2026-12-28 | shelf: 365d | about: vision, benchmarks, evals
- **What it says:** After ten years of everyone using the same ImageNet test, Recht's team made a new one by the same recipe. Scores fell 11 to 14 points, though better models stayed better. They blamed slightly harder pictures, not years of tuning to the old test. Engstrom's team then showed that noise in the human ratings used to choose pictures had tilted the new set. Corrected for that, only about 3.6 of 11.7 points (give or take 1.5) stayed unexplained.
- **Source:** Do ImageNet Classifiers Generalize to ImageNet?, https://arxiv.org/abs/1902.10811; Identifying Statistical Bias in Dataset Replication, https://arxiv.org/abs/2005.09619. Abstracts only.
- **Kind:** measured. Two academic studies that differ on the size and cause of the effect. Both sides are in this finding.
- **Current?** The drop is real but its size and cause hold only in part. Do not quote the 11 to 14 points without the correction.
- **Find on page:** "11% - 14% on ImageNet"; "accuracy drop remains unaccounted for"

#### D4. Changes to a picture too small to see can flip the answer, and this was still unsolved in 2024
- **Track:** status: current | by: Lawrence Livermore National Laboratory (Brian Bartoldson and others); Christian Szegedy and others | from: expert | published: 2024-04-14 | checked: 2026-12-28 | shelf: 365d | about: vision, security, neural-networks
- **What it says:** Szegedy's team found in 2013 that a carefully chosen, invisible change makes a network misread an image, and that the same change can fool a different network. In 2024, on a simple ten-category test, accuracy was about 100% on normal pictures and 74% at best under one standard attack. The authors predict that scaling up would level off near 90%. In a small test, people also seemed to stop near 90%, because some attacked pictures really no longer show what the label says.
- **Source:** Adversarial Robustness Limits via Scaling-Law and Human-Alignment Studies, https://arxiv.org/abs/2404.09349 (ICML 2024); Intriguing properties of neural networks, https://arxiv.org/abs/1312.6199. Abstracts only.
- **Kind:** measured. One test and one type of attack; the 90% is a projection.
- **Current?** The 74% may have moved since 2024; the public leaderboard could not be read. Attacks on language models are in "Prompt injection, jailbreaks and poisoned data".
- **Find on page:** "surpass the prior SOTA"; "certain imperceptible perturbation"

#### D5. Many failures share one cause: the model learned a shortcut that works on the test but not in life
- **Track:** status: current | by: Robert Geirhos, Matthias Bethge, Felix Wichmann and others | from: expert | published: 2020-04-16 | checked: 2026-12-28 | shelf: 365d | about: neural-networks, vision, evals
- **What it says:** A shortcut is a rule that scores well on the usual benchmark and breaks under harder, more realistic conditions. The authors argue that many of deep learning's problems are symptoms of this. People and animals take shortcuts too. A good score therefore shows that some rule worked, not that the model learned the rule you had in mind. Test on cases where the easy clue and the right answer point different ways.
- **Source:** Shortcut Learning in Deep Neural Networks, https://arxiv.org/abs/2004.07780. Abstract only. The last two sentences are this file's reading of it.
- **Kind:** opinion. A review and perspective, published in Nature Machine Intelligence.
- **Current?** Still a useful way to think about failures. Examples in current models are in "Why models fail".
- **Find on page:** "fail to transfer to more challenging testing conditions"

### E. Embeddings and what networks represent

#### E1. An embedding is a list of numbers that places an item in a space where similar things sit close together
- **Track:** status: current | by: Google (Machine Learning Crash Course) | from: outside | published: live | checked: 2026-12-28 | shelf: never | about: embeddings, machine-learning
- **What it says:** Words, films or products are too many to handle one by one, so a model learns to describe each with a short list of numbers. Distance between the lists then stands for difference. Sometimes a direction has a clear meaning, such as country to capital. Mostly the individual numbers mean nothing to a person. Older embeddings gave each word a single point, so a word with two meanings had both blended together.
- **Source:** Embeddings: Embedding space and static embeddings, https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space. Read in full.
- **Kind:** documented. Teaching material.
- **Current?** Right. Language models now adjust a word's numbers to its context. Using embeddings to search documents is in "Fine-tuning and retrieval - giving a model your data".
- **Find on page:** "relative positions in that space, is not"

#### E2. The famous "king minus man plus woman is queen" results were helped by a rule that banned the input words as answers
- **Track:** status: current | by: University of Groningen (Malvina Nissim, Rik van Noord, Rob van der Goot) | from: expert | published: 2019-05-23 | checked: 2026-12-28 | shelf: 365d | about: embeddings, bias, evals
- **What it says:** Google researchers showed in 2013 that word embeddings support this kind of arithmetic. Nissim's team pointed out that the usual code refuses to return any of the words you put in. Lift that rule and the answer often changes, frequently back to an input word. The much-quoted "man is to doctor as woman is to nurse" is affected: without the rule the answer was "doctor". They agree that word embeddings carry human bias, but say these analogies are a poor way to show it.
- **Source:** Fair is Better than Sensational, https://arxiv.org/pdf/1905.09866, read in part; Efficient Estimation of Word Representations in Vector Space, https://arxiv.org/pdf/1301.3781, introduction.
- **Kind:** measured. A re-analysis of published results.
- **Current?** About single-point word embeddings. Bias in today's models is in "Fairness, privacy and civil rights".
- **Find on page:** "Man is to Doctor as Woman is to Doctor"

#### E3. The usual closeness score between embeddings can be arbitrary, proved for simple models and suspected for deep ones
- **Track:** status: current | by: Netflix (Harald Steck, Chaitanya Ekanadham, Nathan Kallus) | from: expert | published: 2024-03-08 | checked: 2026-12-28 | shelf: 365d | about: embeddings, rag
- **What it says:** Cosine similarity measures the angle between two lists of numbers and is the default way to ask how alike two things are. For some simple models the authors prove that equally good versions of the same model give different similarities. For others the score depends on a training setting that nobody chose with similarity in mind. They expect hidden effects of the same kind in deep networks and warn against using the score blindly.
- **Source:** Is Cosine-Similarity of Embeddings Really About Similarity?, https://arxiv.org/abs/2403.05440. Abstract only.
- **Kind:** measured. Mathematics for linear models; the step to deep networks is argument.
- **Current?** The mathematics does not date. Models trained directly on cosine similarity are less exposed, which is background and not from this page.
- **Find on page:** "can yield arbitrary and therefore meaningless"

#### E4. Models can learn to see from unlabelled or loosely captioned pictures, then sort things they were never given labels for
- **Track:** status: current | by: OpenAI (Alec Radford and others); Google (Ting Chen, Geoffrey Hinton and others) | from: expert | published: 2021-02-26 | checked: 2026-12-28 | shelf: 365d | about: vision, embeddings, pretraining
- **What it says:** OpenAI's CLIP learned from 400 million pictures and captions taken from the internet by working out which caption belongs to which picture. This put both in one embedding space, so a picture can be sorted by comparing it with written descriptions. It matched a standard 2015 network on ImageNet without using any of that network's 1.28 million labelled examples. Google's SimCLR (2020) used no text at all: it learned to recognize two altered copies of the same picture.
- **Source:** Learning Transferable Visual Models From Natural Language Supervision, https://arxiv.org/abs/2103.00020; A Simple Framework for Contrastive Learning of Visual Representations, https://arxiv.org/abs/2002.05709. Abstracts only.
- **Kind:** measured. Each lab testing its own method on public benchmarks.
- **Current?** Stronger successors exist; the method became standard.
- **Find on page:** "predicting which caption goes with which image"; "76.5% top-1 accuracy"

#### E5. The claim that all large models converge on one picture of reality shrinks when the measurement is corrected
- **Track:** status: partly | by: MIT (Minyoung Huh, Phillip Isola and others); EPFL (Fabian Gröger, Shuo Wen, Maria Brbić); Salk Institute (David Litman, Terrence Sejnowski) | from: expert | published: 2024-05-13 | checked: 2026-12-28 | shelf: 365d | about: embeddings, neural-networks, vision
- **What it says:** Huh's team proposed the "Platonic representation hypothesis": as vision and language models grow, they judge the distance between things more and more alike, as if approaching one shared picture of the world. Gröger's team showed that the scores used rise just because a model is wider or deeper. After correction, the overall agreement mostly disappears. What remains is agreement about which items are near neighbours, though not about how far apart they are. In one narrow field the agreement is strong: in December 2026 chess networks of quite different designs could be joined, the first layers of one feeding the last layers of another through a simple conversion, and still played well.
- **Source:** The Platonic Representation Hypothesis, https://arxiv.org/abs/2405.07987; Revisiting the Platonic Representation Hypothesis, https://arxiv.org/abs/2602.14486 (ICML 2026); All Strong Chess AIs Are Alike, https://arxiv.org/abs/2612.09309. Abstracts only.
- **Kind:** measured. Three academic groups; the chess paper is a preprint about one game with clear right and wrong.
- **Current?** The 2024 claim holds only in part after the 2026 correction. No reply from the first group was found.
- **Find on page:** "toward a shared statistical model of reality"; "largely disappears after calibration"; "converge on a shared internal representation"

#### E6. Search with one embedding per document fails on some very simple tests, and the reason is disputed
- **Track:** status: current | by: Google DeepMind and Johns Hopkins (Orion Weller and others); Microsoft Research India (Archish S and others) | from: expert | published: 2025-08-28 | checked: 2026-12-28 | shelf: 365d | about: embeddings, rag, search
- **What it says:** Weller's team proved that the length of an embedding limits which groups of documents a search can return. On their simple test, leading models struggled to find even 20% of the right documents in their top 100. Microsoft researchers answered in 2026 that length alone is unlikely to be the cause, since fairly short embeddings are enough in theory. They blame unfamiliar material and a mismatch between "similar" and "relevant". Retraining on the test's style helped, but cut results on a standard search benchmark by more than half.
- **Source:** On the Theoretical Limitations of Embedding-Based Retrieval, https://arxiv.org/html/2508.21038 (ICLR 2026), read in part; Beyond Dimensionality, https://arxiv.org/abs/2603.29519, abstract.
- **Kind:** measured. Two industry labs; the reply is a preprint. Both sides are in this finding.
- **Current?** Unresolved. Practical choices for document search are in "Fine-tuning and retrieval - giving a model your data".
- **Find on page:** "20% recall@100"; "dimensionality alone is unlikely to account for the observed failures"

### F. Learning by trial and error

#### F1. In reinforcement learning an agent tries things, gets a reward signal, and learns which actions pay off in the long run
- **Track:** status: current | by: OpenAI (Spinning Up) | from: expert | published: live | checked: 2026-12-28 | shelf: never | about: rl
- **What it says:** The agent sees the state of its world, acts, and gets a number saying how well things are going. Its rule for choosing actions is the policy. Its aim is the largest total reward over time, not the best next step, so later rewards are often counted for a little less. Most methods also estimate value: how much reward to expect from here on. The page calls the choice of reward critically important, because the reward is all the agent is trying to increase.
- **Source:** Part 1: Key Concepts in RL, https://spinningup.openai.com/en/latest/spinningup/rl_intro.html. Most of the page read. The last clause is this file's wording.
- **Kind:** documented. Teaching material.
- **Current?** Definitions. How this trains chatbots is in "Post-training - RLHF, constitutional AI and reinforcement learning"; agents gaming their reward is in "Misalignment - deception, reward hacking and sabotage".
- **Find on page:** "how they learn by trial and error"

#### F2. Given only the rules, one method learned chess, shogi and Go by playing itself and beat a leading program in each
- **Track:** status: history | by: DeepMind (David Silver, Demis Hassabis and others) | from: expert | published: 2017-12-05 | checked: 2026-12-28 | shelf: never | about: rl, history
- **What it says:** AlphaZero's network suggests promising moves and guesses who will win. A separate copy was trained for each game. It played itself millions of times and learned from the results, with no human games. In 100-game matches it beat Stockfish, the 2016 computer chess champion, with 28 wins, 72 draws and no losses, and the shogi champion Elmo with 90 wins, 2 draws and 8 losses. In Go it won 60 to 40 against DeepMind's own earlier AlphaGo Zero, in a version trained for three days. It looked at 80,000 chess positions a second against Stockfish's 70 million, because the network told it where to look. Training used thousands of specialized chips.
- **Source:** Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm, https://arxiv.org/html/1712.01815. Read in part.
- **Kind:** measured. DeepMind testing its own system in matches it set up, at a fixed minute per move and on its own specialized chips; preprint version.
- **Current?** A record. It worked where the rules are exact and games are free to play. Being superhuman on average did not mean having no weak spots (F3).
- **Find on page:** "losing zero games to Stockfish"

#### F3. Superhuman Go programs lose to simple tricks, and three kinds of defence all failed against new attackers
- **Track:** status: current | by: FAR AI and others (Tony Wang, Adam Gleave, Stuart Russell and others) | from: expert | published: 2022-11-01 | checked: 2026-12-28 | shelf: 365d | about: rl, security, neural-networks
- **What it says:** The team trained an attacker that beat KataGo, a program far above human level, in more than 97% of games. It did not play good Go; it lured KataGo into blunders. People could learn the trick and win too. In 2024 they tried training on such positions, repeated rounds of attack and defence, and a different network design. Some defences stopped the known attacks. None held against freshly trained attackers.
- **Source:** Adversarial Policies Beat Superhuman Go AIs, https://arxiv.org/abs/2211.00241 (ICML 2023); Can Go AIs be adversarially robust?, https://arxiv.org/abs/2406.12843 (AAAI 2025). Abstracts only.
- **Kind:** measured. Attacks on openly available Go programs.
- **Current?** No later defence was looked for. It is the clearest case that average strength and reliability are different things.
- **Find on page:** ">97% win rate against KataGo"; "none withstand freshly trained adversaries"

#### F4. Reinforcement learning results can change with luck alone, so a handful of runs proves little
- **Track:** status: current | by: McGill University (Peter Henderson, Joelle Pineau and others); Google and Mila (Rishabh Agarwal, Marc Bellemare and others) | from: expert | published: 2017-09-19 | checked: 2026-12-28 | shelf: 365d | about: rl, evals
- **What it says:** Henderson's team ran the same method with the same settings ten times, changing only the random starting point. Split into two groups of five, the results looked like two different methods. Agarwal's team found in 2021 that comparing plain averages from a few runs led to wrong or shaky conclusions on several standard tests. They recommend reporting a range, and the average of the middle half of scores.
- **Source:** Deep Reinforcement Learning that Matters, https://arxiv.org/html/1709.06560, section on random seeds; Deep Reinforcement Learning at the Edge of the Statistical Precipice, https://arxiv.org/abs/2108.13264 (NeurIPS 2021 outstanding paper), abstract.
- **Kind:** measured. Controlled re-runs.
- **Current?** Good advice for any comparison with few runs, including tests of prompts and agents.
- **Find on page:** "just from varying random seeds"; "interquartile mean"

### G. The argument about how machines should learn

#### G1. Rich Sutton's "bitter lesson": general methods that use more computation beat built-in human knowledge
- **Track:** status: disputed | by: Rich Sutton | from: expert | published: 2019-03-13 | checked: 2026-12-28 | shelf: 365d | about: scaling, machine-learning, history | see: G2
- **What it says:** Looking back over 70 years, Sutton says researchers keep building in what they know about chess, Go and other problems, and keep being overtaken by search and learning that simply use more computing. His reason is that computing keeps getting cheaper. Human knowledge helps in the short run, but it takes up time and makes systems harder to scale.
- **Source:** The Bitter Lesson, https://www.cs.utexas.edu/~eunsol/courses/data/bitter_lesson.pdf, a university course's copy; the author's own page could not be read. Opening sections read.
- **Kind:** opinion. An essay by a founder of reinforcement learning, using chosen examples.
- **Current?** Widely quoted and still argued over, including by its author (G3).
- **Find on page:** "general methods that leverage"

#### G2. Rodney Brooks answers that human ingenuity never left; it moved into designing networks and data
- **Track:** status: disputed | by: Rodney Brooks | from: expert | published: 2019-03-19 | checked: 2026-12-28 | shelf: 365d | about: scaling, machine-learning, robots | see: G1
- **What it says:** Brooks, a veteran roboticist, points out that image networks work because people built in the idea that an object can appear anywhere in the picture. Most new problems still need someone to design the network and its training. People learn from a handful of examples while networks may need billions. And the cost in chips and power has to be counted.
- **Source:** A Better Lesson, https://rodneybrooks.com/a-better-lesson/. Read in full.
- **Kind:** opinion. An expert's argument.
- **Current?** His examples are from 2019. Transformers for images (B3) later weakened the first point; the others are still argued.
- **Find on page:** "I think Sutton is wrong for a number of reasons"

#### G3. Sutton says language models only imitate people, and that agents learning from experience will overtake them
- **Track:** status: disputed | by: Rich Sutton; Google DeepMind (David Silver) | from: expert | published: 2025-09-26 | checked: 2026-12-28 | shelf: 365d | about: rl, continual-learning, scaling | see: G4
- **What it says:** Sutton argues that a language model predicts what a person would say, not what will happen, and does not change when the world surprises it. He says animals do not learn from labelled examples, and that gradient descent solves the problems it is given but does nothing to make a system generalize well. He allows that language models are in some ways a case of his own bitter lesson. He and Silver wrote in 2025 that useful human data is running short and that imitation alone probably cannot pass human ability in many important areas.
- **Source:** Dwarkesh Patel podcast, https://www.dwarkesh.com/p/richard-sutton, transcript read in part; Welcome to the Era of Experience, https://storage.googleapis.com/deepmind-media/Era-of-Experience%20/The%20Era%20of%20Experience%20Paper.pdf, opening read.
- **Kind:** opinion. A founder of the field arguing for his own approach.
- **Current?** An open dispute. Today's models already mix imitation with reinforcement learning.
- **Find on page:** "large language models are about mimicking people"; "likely cannot achieve superhuman intelligence"

#### G4. Others reply that imitation is a good starting point, and Dario Amodei doubts the missing abilities are real barriers
- **Track:** status: disputed | by: Dwarkesh Patel; Andrej Karpathy; Anthropic (Dario Amodei) | from: expert | published: 2025-10-04 | checked: 2026-12-28 | shelf: 365d | about: rl, continual-learning, scaling, pretraining | see: G3
- **What it says:** Patel says models could not have learned olympiad maths by trial and error from nothing; they needed a base learned from human text. He agrees that learning on the job is missing. Karpathy calls today's models "ghosts", blurred copies of human writing rather than animals, and holds his view with stated uncertainty. Amodei said in February 2026 that he still believes a few things matter, mainly computing, data and a good goal. He admits models need far more data than people. He thinks most of the value may come without learning on the job, and sees a good chance that it is solved within a year or two.
- **Source:** Some thoughts on the Sutton interview, https://www.dwarkesh.com/p/thoughts-on-sutton; Animals vs Ghosts, https://karpathy.bearblog.dev/animals-vs-ghosts/ (1 October 2025); Dario Amodei interview, https://www.dwarkesh.com/p/dario-amodei-2 (13 February 2026), transcript read in part.
- **Kind:** opinion. A podcast host, a researcher who wrote this before joining Anthropic in May 2026, and the head of Anthropic, whose business depends on scaling.
- **Current?** Open. Amodei's "year or two" runs to early 2028.
- **Find on page:** "Imitation learning is continuous with and complementary to RL"; "It is about summoning ghosts"; "it's a hypothesis I still hold"

### H. The AI that is not a language model

#### H1. Recommenders can describe each person's taste and each film's traits as two lists of numbers and match them
- **Track:** status: current | by: Yehuda Koren (Yahoo Research), Robert Bell and Chris Volinsky (AT&T Labs) | from: expert | published: 2009-08 | checked: 2026-12-28 | shelf: never | about: machine-learning, embeddings
- **What it says:** Nobody has to describe the films. From past ratings alone, the method finds a list of hidden traits for every film and a matching list of tastes for every viewer. Multiplying the two together predicts the rating. It can also allow for generous raters, for what people watch without rating, and for tastes that change. The authors led the Netflix Prize, a contest to beat Netflix's own predictions by 10%. Their 2007 entry was 8.43% better.
- **Source:** Matrix Factorization Techniques for Recommender Systems, https://www.cs.columbia.edu/~blei/fogm/2023F/readings/KorenBellVolinsky2009.pdf. Read in part.
- **Kind:** measured. Contestants describing their own method.
- **Current?** The basic idea lives on in embedding-based recommenders. Large services have since moved to more complex systems (H3, H4).
- **Find on page:** "8.43 percent better than Netflix"

#### H2. When researchers re-tested new recommendation methods, most failed to beat simpler or well-tuned older ones, in 2019 and again in 2026
- **Track:** status: current | by: Politecnico di Milano and University of Klagenfurt (Maurizio Ferrari Dacrema, Michael Benigni, Dietmar Jannach and others) | from: expert | published: 2026-12-13 | checked: 2026-12-28 | shelf: 365d | about: machine-learning, evals
- **What it says:** In 2019 only 7 of 18 neural recommenders from top conferences could be reproduced, and 6 of the 7 were often beaten by simple methods. The group went back to seven papers from a leading 2024 conference. All had shared code for their own method, but only two for the methods they compared against. Against properly tuned older methods, only one of the seven came out ahead in most settings. A separate check of nine recommenders based on diffusion, the technique behind image generators, fully reproduced only 25% of the reported results, and well-tuned simpler methods beat them.
- **Source:** Keep Defeating Defaults?, https://arxiv.org/html/2612.20728, read in part; Are We Really Making Much Progress?, https://arxiv.org/abs/1907.06902, abstract; Diffusion Recommender Models and the Illusion of Progress, https://arxiv.org/abs/2505.09364, abstract.
- **Kind:** measured. Academic reproductions by one research group; the newest is a preprint on a small sample.
- **Current?** About academic tests on stored data, not live tests at companies (H3, H4). A 2026 benchmark of 14 diffusion recommenders is more hopeful about them (https://arxiv.org/abs/2609.34404), but its abstract mentions no comparison with simple methods.
- **Find on page:** "only one approach reliably outperformed baselines"; "Only 7 of them could be reproduced"; "Only 25% of reported results are fully reproducible"

#### H3. Two months of improvements to Netflix's recommender raised viewing by 0.37% and moved it from the biggest hits to mid-popularity titles
- **Track:** status: current | by: Netflix (Guy Aridor, Nathan Kallus and others) | from: expert | published: 2026-08-21 | checked: 2026-12-28 | shelf: 365d | about: machine-learning, adoption, business
- **What it says:** For 60 days in early 2025, some of 8.5 million subscribers kept a frozen recommender while others got every improvement. The improvements raised hours watched by 0.37% and days with any viewing by 0.21%. Viewing became slightly less concentrated: the top 5% of titles lost share to the middle group, and the least popular half hardly changed. That goes against the common idea that recommenders mostly push hits or obscure titles.
- **Source:** Recommendation Quality and the Concentration of Consumption, https://arxiv.org/html/2608.21274. Read in part.
- **Kind:** measured. A large randomized test, but every author worked at Netflix during the project. Preprint, one service.
- **Current?** It measures recent improvements to an already strong system, not recommendations against none.
- **Find on page:** "view hours increased by 0.37%"

#### H4. Netflix has tested a recommender built on a language model on live traffic, and Meta runs one inspired by them, with small reported gains
- **Track:** status: current | by: Netflix (Ying Li, Ashish Rastogi and others); Meta | from: expert | published: 2026-08-10 | checked: 2026-12-28 | shelf: 120d | about: machine-learning, meta, business, adoption
- **What it says:** Netflix's GenRec writes a member's history out as text and lets a language model rank the catalogue, in place of thousands of hand-built signals. In a four-week test on about 10% of traffic it improved the main measure by 0.006%, which Netflix calls statistically meaningful at its size. It needed about 40 times fewer labelled examples in its final training stage, not counting the earlier stage that adapts the model. Meta told investors that a system "inspired by LLMs" is now used for about half of Facebook Reels views and raised Reels watch time by 1%.
- **Source:** GenRec, https://arxiv.org/html/2608.10257v1, sections 1, 4 and 5; Meta Q3 2026 earnings call, https://s21.q4cdn.com/399680738/files/content_files/META-Q3-2026-Earnings-Call-Transcript.pdf, finance chief's remarks.
- **Kind:** measured by Netflix on its own system; Meta's figures are claims to investors with no method given. The two percentages measure different things and cannot be compared.
- **Current?** Autumn 2026. Netflix tested it only on recommendations worked out in advance, not live ones.
- **Find on page:** "+0.006% relative improvement on our core online metric"; "generative retrieval"

#### H5. Google's TimesFM-3 forecasts from your past numbers with no training, but the free download is not for commercial use
- **Track:** status: current | by: Google (Ayush Jain, Rajat Sen) | from: expert | published: 2026-08-31 | checked: 2026-12-28 | shelf: 120d | about: google, forecasts, machine-learning
- **What it says:** It is a transformer with 330 million parameters, trained in advance on more than a trillion data points from real and made-up series. It can forecast several related series together, use known future events such as promotions, and give a range as well as a single number. Google ranks it first among ready-made models on three public benchmarks. Versions up to 2.5 can be used freely. Version 3.0's downloadable weights are for non-commercial use only; businesses have to go through Google Cloud.
- **Source:** TimesFM-3, https://research.google/blog/timesfm-3-a-zero-shot-foundation-model-for-multivariate-forecasting/; licence notice, https://github.com/google-research/timesfm. Read in full and in part.
- **Kind:** documented. A company ranking its own product, and only against other ready-made models. For outside tests see H6.
- **Current?** Current in December 2026. Check the licence page before use.
- **Find on page:** "330 million parameters"; "restricted to non-commercial, non-production use"

#### H6. Outside tests of ready-made forecasters are mixed: ahead of classical methods on some data, level or behind on other data
- **Track:** status: current | by: Ebrahim Khaled Ebrahim and others; Junction AI (Iman Kohyarnejadfard, Vance Reavie); Mahdi Naser Moghadasi, Faezeh Ghaderi | from: expert | published: 2026-12-04 | checked: 2026-12-28 | shelf: 120d | about: forecasts, google, evals
- **What it says:** On 7,200 simulated series, TimesFM-3's error was never more than 1.31 times the best method's, while every classical method reached at least 2.2 times somewhere. Four other ready-made models did not show this steadiness. With four or more seasonal cycles of history, a classical method (ARIMA) was 21 to 24% more accurate on seasonal data generated by ARIMA's own kind of process. On real economic series the two were level. On unseen weekly shop sales, forecast four weeks ahead, four leaders tied: two ready-made models, one classical method and one trained network. The cheapest, the ready-made Chronos-2, took 2.3 seconds per 1,000 series; the classical one took 3,404. In a third study, on data newer than the models, ready-made models won five of seven groups, lost one and tied one. The biggest win, 28% less error than the best classical method, was on Wikipedia page views, the kind of data TimesFM was mostly trained on.
- **Source:** Foundation or Formula?, https://arxiv.org/abs/2610.00589; Cost-Aware Benchmarking, https://arxiv.org/abs/2612.08361; A Later Test Set Is Not a New Domain, https://arxiv.org/abs/2609.10357. Abstracts only.
- **Kind:** measured. Three preprints, one from a company. The first tested TimesFM-3 and the second its predecessor, 2.5; the third's abstract does not say which version.
- **Current?** Recent, in a fast field. The first study's result holds only for short horizons. Ask whether your kind of data resembles what the model was trained on.
- **Find on page:** "neither family dominates"; "four models were statistically indistinguishable in accuracy"; "removes memorisation of a window but not familiarity"

#### H7. Much claimed progress in forecasting came from weak comparisons, so always include "tomorrow equals today"
- **Track:** status: partly | by: Ailing Zeng and others (Chinese University of Hong Kong); Hugging Face; Christoph Bergmeir (Universidad de Granada, Monash University) | from: expert | published: 2022-05-26 | checked: 2026-12-28 | shelf: 365d | about: forecasts, transformers, evals
- **What it says:** In 2022 a one-layer model beat the leading transformer forecasters on all nine real datasets, often by a lot. Hugging Face staff answered in 2023 that with equal model sizes and matched settings the transformer did better. Bergmeir argued in 2024 that many leading papers test wrongly. On exchange rates, a popular test, the naive forecast that nothing changes beats several well-known deep models.
- **Source:** Are Transformers Effective for Time Series Forecasting?, https://arxiv.org/abs/2205.13504, abstract; Yes, Transformers are Effective for Time Series Forecasting, https://huggingface.co/blog/autoformer, read in part; Fundamental limitations of foundational forecasting models, https://cbergmeir.com/talks/bergmeir2024NeurIPSInvTalk.pdf, slides read in part.
- **Kind:** measured, plus one expert's talk. Hugging Face distributes the model it defended.
- **Current?** The models are overtaken (H5). The advice on simple comparisons holds: in 2026 every method still tied with a naive forecast on daily exchange rates (H6, third study).
- **Find on page:** "outperforms existing sophisticated Transformer-based LTSF models in all cases"; "is not better than Transformers as claimed"; "Always use the right and simple benchmarks"

#### H8. [Overtaken in part, see H9] In 2022 decision trees still beat deep learning on ordinary tables
- **Track:** status: partly | by: Inria and Sorbonne (Léo Grinsztajn, Edouard Oyallon, Gaël Varoquaux) | from: expert | published: 2022-07-18 | checked: 2026-12-28 | shelf: 365d | about: machine-learning, neural-networks | see: H9
- **What it says:** On 45 tables of about 10,000 rows, tree methods such as XGBoost and random forests stayed ahead of neural networks even after long tuning. The authors gave three reasons. Tables contain useless columns that distract networks. Each column has its own meaning, which some networks blur. And the patterns are often jagged, while networks prefer smooth ones. In a 2020 contest to forecast 42,840 Walmart sales series, most leading entries used boosted trees. The winner beat the best standard method by 22.4%, yet only 7.5% of teams beat that method at all.
- **Source:** Why do tree-based models still outperform deep learning on tabular data?, https://arxiv.org/html/2207.08815, read in part; The M5 Accuracy competition, https://statmodeling.stat.columbia.edu/wp-content/uploads/2021/10/M5_accuracy_competition.pdf, October 2020 preprint, read in part.
- **Kind:** measured. An academic benchmark, and a contest reported by its organizers.
- **Current?** The ranking has changed for small and medium tables (H9). The reasons still help explain hard cases, and tuned trees remain a strong choice (H11). The paper's first author later led the report on a neural model that beats trees.
- **Find on page:** "tree-based models remain state-of-the-art on medium-sized data"; "an impressive 22.4% for the winning team"

#### H9. Ready-made table models from Prior Labs and Google now top the main benchmark, by their makers' own reports
- **Track:** status: current | by: Prior Labs (Frank Hutter and others); Google (Weihao Kong, Abhimanyu Das) | from: expert | published: 2026-09-15 | checked: 2026-12-28 | shelf: 120d | about: machine-learning, google, leaderboards, benchmarks | see: H10
- **What it says:** You give the model your labelled rows and the rows to predict, and it answers with no training step. Both companies trained on made-up tables. Google's TabFM (June 2026) reported beating heavily tuned standard methods on TabArena, the main benchmark. Prior Labs' TabPFN-3.5 (September) reports beating TabFM by 84 rating points in a tenth of the time, and handling a million rows. Its downloadable weights allow research and evaluation, but neither the model nor its outputs may be used commercially without a paid licence.
- **Source:** TabPFN-3.5: Technical Report, https://arxiv.org/html/2609.17895v4, sections 1, 2 and 4; Introducing TabFM, https://research.google/blog/introducing-tabfm-a-zero-shot-foundation-model-for-tabular-data/. Read in part and in full.
- **Kind:** measured. Companies testing their own products. The researcher who led the TabArena paper was listed at Prior Labs by June 2026 (H10).
- **Current?** The top spot changes within months. See H10 for where these models still lose.
- **Find on page:** "beats TabFM by 84 Elo points"; "trained entirely on hundreds of millions of synthetic"

#### H10. Ready-made table models do best below 100,000 rows; on larger or grouped data tuned older methods still lead
- **Track:** status: current | by: Lennart Purucker, Nick Erickson, Gaël Varoquaux, Frank Hutter and others (Prior Labs, University of Freiburg, Inria) | from: expert | published: 2026-06-29 | checked: 2026-12-28 | shelf: 120d | about: machine-learning, benchmarks, evals | see: H9
- **What it says:** BeyondArena tested 11 models on 142 tables, including the harder cases where the model must predict a later period or a group it never saw, such as a new hospital. Ready-made models were clearly best on 50% of tables and level with the best on another 20%. They fell behind on grouped data and above 100,000 rows. TabPFN-3.5 came out later. Its own report says tuned ensembles of ordinary neural networks still score highest on grouped, time-ordered and large data, with the gap much smaller. Below 100,000 rows it reports leading overall and drawing level on grouped and time-ordered tables.
- **Source:** Beyond IID: How General Are Tabular Foundation Models, Really?, https://arxiv.org/html/2606.30410, read in part; TabPFN-3.5: Technical Report, https://arxiv.org/html/2609.17895v4, section 2.2 and appendix C.2.3.
- **Kind:** measured. Several authors work for Prior Labs, and they report their own models' weak spot. In the TabPFN-3.5 report, TabPFN models were shown which group each row belongs to on some tasks, a small departure from the benchmark's usual procedure that raised their grouped scores.
- **Current?** The size limit still holds by the maker's own numbers. The grouped-data claim needs an outside check.
- **Find on page:** "still dominate on grouped or large data"; "Tuned and ensembled MLPs retain the highest performance"

#### H11. An independent test found TabPFN-3.5 ahead of tuned trees at spotting customers about to leave, but not on every dataset
- **Track:** status: current | by: Jahangirnagar University (Ismail Hossain Polas) | from: expert | published: 2026-11-06 | checked: 2026-12-28 | shelf: 365d | about: machine-learning, evals, business | see: H9
- **What it says:** An earlier comparison had these models crushing tree methods, but the trees had not been tuned. Against properly tuned trees, TabPFN-3.5 earned significantly more expected profit on two real phone-company datasets, by 1.9% and 7.6%. On a third it was ahead by 14.3%, but not by a statistically safe margin. On two invented datasets no ready-made model was clearly different. A rival ready-made model gave poor probabilities until they were corrected.
- **Source:** Tabular Foundation Models vs Tuned Gradient Boosting for Telecom Churn, https://arxiv.org/abs/2611.12942. Abstract only.
- **Kind:** measured. One author, a preprint, five public datasets. No link to the companies was seen.
- **Current?** The only outside test of TabPFN-3.5 found. The author says it describes these datasets, not phone companies in general.
- **Find on page:** "used untuned gradient-boosted trees (GBDTs) and ranking metrics only"

#### H12. An image generator, lightly retrained, matched or beat specialist vision programs on tests new to both, at much higher running cost
- **Track:** status: current | by: Google DeepMind (Valentin Gabeur, Kaiming He, Saining Xie and others) | from: expert | published: 2026-04-22 | checked: 2026-12-28 | shelf: 120d | about: google, vision, images
- **What it says:** Google took its image generator Nano Banana Pro and taught it to draw its answers: colour each object, or shade a picture by distance. The result, Vision Banana, beat leading specialists at judging distance and on three tests of outlining objects, when neither had been trained on the test's own kind of data. Specialists that had been trained on it often stayed well ahead: 84.2 against 69.9 on a street-scene test. Segment Anything 3 also won on one test built from its own data. The authors suggest that learning to generate images may do for vision what predicting text did for language. They note that it costs far more to run than small specialist models.
- **Source:** Image Generators are Generalist Vision Learners, https://arxiv.org/html/2604.20329. Read in part.
- **Kind:** measured. A company testing its own model; preprint.
- **Current?** No independent follow-up was looked for. For a fixed job at volume, a small specialist is still the cheaper choice. More in "Seeing - images, documents and screens".
- **Find on page:** "beating or rivaling zero-shot domain-specialists"; "significantly higher computational overhead"

## Not covered

- An independent benchmark of TabPFN-3.5 beyond one study of phone customers, and outside tests of TimesFM-3 on real business data. Web searching ran out during the final check, so later results may exist.
- How widely older machine learning is used outside UK finance, or in 2026. B2 is one survey from 2024.
- The current record for resisting invisible image changes (D4). The public leaderboard could not be read.
- Reinforcement learning methods in any depth. F1 gives the vocabulary only, and no major new result from late 2026 was found.
- Recommenders at YouTube, TikTok, Amazon and Spotify, and what recommenders do to people. Everything here on live systems is a company reporting on itself.
- Older methods still in wide use, such as clustering, support vector machines and Bayesian models.
- Weather forecasting ("AI as a scientist - physics, materials and the lab") and protein models ("Biology and drug discovery").
- Close to half of the findings rest wholly or mainly on abstracts; each Source line says which.
