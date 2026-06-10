# Mathematics for AI — Master Tracker

> **Goal:** Read and fully understand current AI research papers, deriving the math yourself.
> **Background:** Undergrad STEM (calculus + some linear algebra).
> **Pace:** 5 study days/week × ~90 min = 8–10 hrs/week.
> **Started:** 2026-06-10 · **Estimated finish:** ~13 months (56 weeks of content)

---

## How to use this system (daily loop)

At the start of each study day, tell Claude which day you're on (e.g., **"Day 3.2"** = Stage week 3, session 2). Claude will then:

1. **Review quiz first** — quiz you interactively on that day's spaced-repetition topics. You answer before any solutions are shown.
2. **Run the session** — walk you through the day's topic, resource, and "do" task from the stage file.
3. **Daily quiz** — administer the 3–5 questions interactively (answers stay hidden until you attempt).
4. **Log it** — record date, scores, and notes in the Progress Log below.

**Session anatomy (90 min):** 10 min review quiz → ~35 min reading/watching → ~40 min "do" task → 5 min daily quiz.

### Spaced-repetition scheme

Each session's **Review** block lists prior sessions to re-quiz, at these intervals (measured in study days):

| Interval | Means |
|---|---|
| 1-day | previous session |
| 3-day | 3 sessions back |
| 1-week | 5 sessions back |
| 1-month | 20 sessions back |

### Rules

- **Checkpoint pass:** ≥ 70% on the weekly 10-question checkpoint. **Under 70% → insert a remediation day** (re-study weak items, retake a variant quiz) before starting the next week.
- **Gate pass:** each stage ends in a gate assessment (mini-project or paper exercise). You must pass before advancing to the next stage. Failing a gate → 1-week targeted remediation, then re-attempt.
- **Mastery bar for daily quizzes:** informal, but 2 consecutive days under 60% should trigger a slow-down (repeat the day with a different resource).

---

## Stage overview

| Stage | Theme | Weeks | File | Gate |
|---|---|---|---|---|
| 1 | Core foundations: linear algebra, multivariable calculus, probability | 12 | [stage-1-core-foundations.md](stage-1-core-foundations.md) | Derive backprop for a 2-layer network by hand + NumPy implementation verified by finite differences |
| 2 | ML math layer: statistics/inference, convex optimization, information theory | 10 | [stage-2-ml-math-layer.md](stage-2-ml-math-layer.md) | Written exam: bias–variance decomposition, SVM dual via KKT, KL ≥ 0 and cross-entropy = MLE; implement Newton-method logistic regression |
| 3 | Classical ML with rigor (Bishop/Murphy) + NumPy implementations | 10 | [stage-3-classical-ml.md](stage-3-classical-ml.md) | From-scratch GMM-EM, GP regression, gradient boosting; reproduce 3 PRML figures; oral defense of derivations |
| 4 | Deep learning: theory, transformers, VAEs/diffusion, RL math | 12 | [stage-4-deep-learning.md](stage-4-deep-learning.md) | Annotate **every** equation in "Attention Is All You Need"; derive ELBO and DDPM loss from a blank page |
| 5 | Research fluency: high-dim probability, NTK, optimal transport, weekly arXiv reads | 12+ | [stage-5-research-fluency.md](stage-5-research-fluency.md) | Pick a current arXiv paper; reproduce all derivations + write a referee-style report |

---

## Stage 1 milestones — Core foundations (12 weeks)

- [ ] **W1** Vectors, span, linear independence, basis; matrices as linear maps
- [ ] **W2** Linear systems, Gaussian elimination, inverses, rank, four fundamental subspaces
- [ ] **W3** Norms, inner products, orthogonality, projections, Gram–Schmidt, least squares
- [ ] **W4** Determinants, eigenvalues/eigenvectors, diagonalization, symmetric & PSD matrices
- [ ] **W5** SVD, low-rank approximation, PCA derived two ways + from-scratch PCA lab
- [ ] **W6** Partial derivatives, gradients, Jacobians; numerical gradient checking
- [ ] **W7** Multivariable chain rule, matrix calculus, Hessians, backprop on computation graphs
- [ ] **W8** Gradient descent, condition number, momentum, Lagrange multipliers
- [ ] **W9** Probability axioms, conditioning, Bayes' rule, discrete random variables
- [ ] **W10** Expectation, variance, LOTUS, continuous RVs, Normal/Exponential/Poisson
- [ ] **W11** Joint distributions, covariance, multivariate Gaussian, Gaussian conditioning
- [ ] **W12** LLN/CLT, MLE preview, gate prep
- [ ] **🚪 STAGE 1 GATE** Backprop derivation (hand + NumPy + finite-difference check) + closed-book mini-exam ≥ 80%

## Stage 2 milestones — ML math layer (10 weeks)

- [ ] **W1** Statistical models, estimators, bias/variance/MSE
- [ ] **W2** MLE properties, Fisher information, Cramér–Rao bound
- [ ] **W3** Bayesian inference: priors, posteriors, conjugacy, MAP
- [ ] **W4** Hypothesis testing, confidence intervals, bootstrap
- [ ] **W5** Convex sets and convex functions (Boyd Ch 2–3)
- [ ] **W6** Convex problems and Lagrangian duality (Boyd Ch 4–5)
- [ ] **W7** KKT conditions; gradient-descent convergence, Newton's method
- [ ] **W8** Stochastic gradient methods and their analysis
- [ ] **W9** Entropy, KL divergence, mutual information (Cover & Thomas Ch 2)
- [ ] **W10** Cross-entropy ↔ MLE, max-entropy, coding intuition
- [ ] **🚪 STAGE 2 GATE** Written derivation exam + Newton-method logistic regression in NumPy

## Stage 3 milestones — Classical ML with rigor (10 weeks)

- [ ] **W1** Probabilistic linear regression + ridge (PRML 3.1) — NumPy implementation
- [ ] **W2** Bias–variance and model selection (PRML 3.2, ESL 7) — CV experiments
- [ ] **W3** Logistic regression, softmax, generative classifiers (PRML 4) — Newton/IRLS from scratch
- [ ] **W4** Kernels and SVMs (PRML 6–7) — kernel ridge from scratch
- [ ] **W5** Gaussian processes (PRML 6.4, Rasmussen Ch 2) — GP regression from scratch
- [ ] **W6** Mixture models and EM (PRML 9) — GMM-EM from scratch
- [ ] **W7** Graphical models and d-separation (PRML 8)
- [ ] **W8** Trees, bagging, gradient boosting (ESL 9–10) — boosting from scratch
- [ ] **W9** MLPs as classical ML (PRML 5) — refactor into a mini library
- [ ] **W10** Consolidation week
- [ ] **🚪 STAGE 3 GATE** 3 from-scratch implementations + 3 reproduced PRML figures + derivation defense

## Stage 4 milestones — Deep learning (12 weeks)

- [ ] **W1** Training fundamentals: init, normalization, optimizers (Adam derivation)
- [ ] **W2** Universal approximation + loss-landscape basics
- [ ] **W3** CNNs and ResNets: convolution math, skip connections
- [ ] **W4** Sequence models: RNNs/LSTMs, vanishing gradients
- [ ] **W5** Attention & transformers I: "Attention Is All You Need" + Annotated Transformer
- [ ] **W6** Transformers II: positional encodings (RoPE), scaling laws; mini-GPT build
- [ ] **W7** VAEs: ELBO derivation, reparameterization trick
- [ ] **W8** Diffusion I: DDPM forward/reverse processes, training loss derivation
- [ ] **W9** Diffusion II: score matching and the SDE view
- [ ] **W10** RL math I: MDPs, Bellman equations, value/policy iteration
- [ ] **W11** RL math II: policy gradient theorem, REINFORCE → PPO, RLHF sketch
- [ ] **W12** Gate prep and assessment
- [ ] **🚪 STAGE 4 GATE** Full equation-by-equation annotation of "Attention Is All You Need" + blank-page ELBO and DDPM derivations

## Stage 5 milestones — Research fluency (12 weeks + ongoing)

> A weekly arXiv paper read (with the structured template in the stage file) runs through this entire stage, in parallel with the topics below.

- [ ] **W1** Sub-gaussian random variables, Hoeffding (Vershynin HDP Ch 2)
- [ ] **W2** Bernstein, sub-exponential variables (HDP Ch 2)
- [ ] **W3** Random vectors in high dimension, concentration of norms (HDP Ch 3)
- [ ] **W4** Random matrices and covariance estimation (HDP Ch 4 sel.)
- [ ] **W5** Uniform convergence, VC dimension, Rademacher complexity
- [ ] **W6** NTK I: linearized training dynamics (Jacot et al. 2018)
- [ ] **W7** NTK II: infinite-width limits, lazy training critiques
- [ ] **W8** Optimal transport I: Monge/Kantorovich, Wasserstein distances
- [ ] **W9** Optimal transport II: entropic OT and Sinkhorn (Peyré–Cuturi)
- [ ] **W10** OT in ML: WGAN, flow matching connections
- [ ] **W11** Paper-reading sprint I (2 papers, full derivation reproduction)
- [ ] **W12** Paper-reading sprint II + gate
- [ ] **🚪 STAGE 5 GATE** Reproduce all derivations of one current arXiv paper + referee-style report

---

## Progress log

> One row per study day. Claude appends a row at the end of each session.
> Review/Daily scores are fractions (e.g., 3/4). Checkpoint only on Day 5s.

| Date | Day | Review quiz | Daily quiz | Checkpoint | Notes |
|---|---|---|---|---|---|
| _2026-06-11_ | _1.1 (example)_ | _—_ | _3/4_ | _—_ | _example row — delete me_ |

## Checkpoint scores

| Checkpoint | Date | Score /10 | Pass (≥7)? | Remediation needed? |
|---|---|---|---|---|
| S1-W1 | | | | |
| S1-W2 | | | | |
| S1-W3 | | | | |
| S1-W4 | | | | |
| S1-W5 | | | | |
| S1-W6 | | | | |
| S1-W7 | | | | |
| S1-W8 | | | | |
| S1-W9 | | | | |
| S1-W10 | | | | |
| S1-W11 | | | | |
| S1-W12 | | | | |

> Stage 2–5 checkpoint rows get added when each stage file is expanded to full daily detail.

## Gate record

| Gate | Attempt | Date | Result | Evidence (file/notes) |
|---|---|---|---|---|
| Stage 1 | 1 | | | |
| Stage 2 | 1 | | | |
| Stage 3 | 1 | | | |
| Stage 4 | 1 | | | |
| Stage 5 | 1 | | | |

## Remediation log

| Date | Triggered by | Weak topics | Action taken | Re-test score |
|---|---|---|---|---|
