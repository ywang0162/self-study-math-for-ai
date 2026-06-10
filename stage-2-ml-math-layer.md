# Stage 2 — The ML Math Layer (10 weeks) — OUTLINE

> **Status: weekly-milestone outline.** When you pass the Stage 1 gate, tell Claude
> *"expand Stage 2 to full daily detail"* and this file gets the same per-day treatment
> as Stage 1 (daily sessions, quizzes, answer keys, spaced-repetition blocks).

**Scope:** Statistics & inference (W1–4) → Convex optimization (W5–8) → Information theory (W9–10)
**Why this order:** MLE/Bayes from Stage 1 Week 12 flows straight into estimation theory; optimization formalizes what you used in Stage 1 Week 8; information theory closes the loop back to cross-entropy.

## Primary resources (all free or standard)

| Code | Resource |
|---|---|
| **Wass** | Wasserman, *All of Statistics* (concise, exactly the right altitude) |
| **MML** | *Mathematics for Machine Learning* Ch 8 (When Models Meet Data) |
| **Boyd** | Boyd & Vandenberghe, *Convex Optimization* — free PDF at stanford.edu/~boyd/cvxbook + lecture videos (EE364a) |
| **C&T** | Cover & Thomas, *Elements of Information Theory*, Ch 2 |
| **Shannon-viz** | Colah's "Visual Information Theory" blog post (warm-up for W9) |

## Weekly milestones

### W1 — Statistical models and estimators
Wass Ch 6–7. Parametric vs nonparametric models; point estimators; bias, variance, MSE and the decomposition `MSE = bias² + variance`; consistency; sampling distributions; standard error.
**Deliverable:** simulation showing bias–variance tradeoff of two estimators of Uniform(0,θ)'s θ (2·mean vs max).
**Checkpoint themes:** compute bias/variance/MSE of simple estimators; explain consistency.

### W2 — Maximum likelihood, properly
Wass Ch 9. MLE invariance/equivariance, consistency, asymptotic normality; **Fisher information**; the **Cramér–Rao bound**; observed vs expected information.
**Deliverable:** derive Fisher information for Bernoulli and Gaussian; verify asymptotic normality of the Bernoulli MLE by simulation.
**Checkpoint themes:** compute I(θ); state and apply Cramér–Rao; MLE asymptotics.

### W3 — Bayesian inference
Wass Ch 11; MML §6.6 (conjugacy, exponential family), §8.4. Priors/posteriors; Beta–Bernoulli and Gaussian–Gaussian conjugate pairs worked fully; MAP vs MLE vs posterior mean; credible intervals; posterior predictive.
**Deliverable:** Beta–Bernoulli coin-flip posterior, updated sequentially and plotted after each flip; show MAP → MLE as data grows.
**Checkpoint themes:** conjugate updates by hand; MAP as regularized MLE (the L2 = Gaussian-prior link).

### W4 — Testing, intervals, bootstrap
Wass Ch 8 (bootstrap), Ch 10 (testing). p-values (and their misreadings), Wald/likelihood-ratio tests, confidence vs credible intervals, the bootstrap as plug-in principle.
**Deliverable:** bootstrap CI for a median and for test-set accuracy of a toy classifier.
**Checkpoint themes:** interpret a p-value correctly; build a bootstrap CI; Wald test by hand.

### W5 — Convex sets and convex functions
Boyd Ch 2–3. Convex sets, hulls, separating hyperplanes (statement); convex functions, first/second-order conditions, operations preserving convexity, conjugate function (light).
**Deliverable:** prove convexity of log-sum-exp and of every loss you've met so far (squared, logistic, hinge).
**Checkpoint themes:** verify convexity 3 ways; epigraph reasoning.

### W6 — Convex problems and duality
Boyd Ch 4–5.1–5.2. Standard forms (LP/QP/SOCP at recognition level); the Lagrangian and the **dual problem**; weak/strong duality, Slater's condition.
**Deliverable:** derive the dual of a QP and of soft-margin SVM (first pass — you'll redo this at the gate).
**Checkpoint themes:** form duals mechanically; explain duality gap.

### W7 — KKT and second-order methods
Boyd §5.5 (KKT), Ch 9 (unconstrained minimization). KKT conditions as the grand unification; complementary slackness; Newton's method and self-concordance (statement only); IRLS preview.
**Deliverable:** solve water-filling via KKT by hand; implement Newton's method for logistic regression (this becomes part of the gate).
**Checkpoint themes:** write KKT for a given problem; argue from complementary slackness.

### W8 — Stochastic gradient methods
Bottou–Curtis–Nocedal survey §1–4 (or equivalent lecture notes). SGD as noisy GD; variance of the gradient estimator; step-size schedules; convergence rate intuition O(1/√T) vs O(1/T); minibatching; preview of Adam (full treatment Stage 4).
**Deliverable:** empirical study — SGD vs GD on logistic regression: loss curves vs wall-clock at 4 batch sizes.
**Checkpoint themes:** why SGD noise floor ∝ η; schedule tradeoffs.

### W9 — Entropy, KL divergence, mutual information
C&T Ch 2 + Colah's visual essay first. Entropy, joint/conditional entropy, chain rules; KL ≥ 0 (Jensen), asymmetry of KL; mutual information as information gain.
**Deliverable:** prove Gibbs' inequality; compute KL between two Gaussians (derive the closed form — it reappears in the VAE in Stage 4).
**Checkpoint themes:** entropy calculations; KL properties and the forward/reverse KL difference.

### W10 — Information theory ⇄ machine learning
C&T §2 leftovers + notes. Cross-entropy = entropy + KL (so minimizing CE = minimizing KL to the data distribution = MLE); maximum-entropy distributions (Gaussian as max-ent under variance constraint); source-coding intuition for "bits"; perplexity as exp(cross-entropy) — what LLM eval numbers mean.
**Deliverable:** one-page derivation chain: MLE ⟺ min KL ⟺ min cross-entropy ⟺ min description length (informal).
**Checkpoint themes:** the equivalence chain; perplexity computations.

## 🚪 Stage 2 Gate

**Part A — Written exam (closed book):**
1. Derive the bias–variance decomposition of expected squared error.
2. Derive the soft-margin SVM dual from the KKT conditions.
3. Prove KL(p‖q) ≥ 0 and derive cross-entropy = MLE.
4. Fisher information + Cramér–Rao application on a fresh distribution.

**Part B — Implementation:** Newton's-method (IRLS) logistic regression in NumPy: derive gradient AND Hessian by hand first, verify both numerically, train on a real dataset, compare iterations-to-convergence vs plain GD.

**Pass bar:** Part A ≥ 80% with derivations (not recollections); Part B verified < 1e-6 gradient/Hessian check.
