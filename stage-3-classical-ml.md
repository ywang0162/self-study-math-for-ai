# Stage 3 — Classical ML with Rigor (10 weeks) — OUTLINE

> **Status: weekly-milestone outline.** When you pass the Stage 2 gate, tell Claude
> *"expand Stage 3 to full daily detail."*

**Scope:** The classical ML canon, done the Bishop/Murphy way: every model gets (a) a probabilistic derivation, (b) a NumPy implementation from scratch, (c) a reproduced textbook figure.
**Rule for the whole stage:** no sklearn for the core fit (only for data loading and answer-checking).

## Primary resources

| Code | Resource |
|---|---|
| **PRML** | Bishop, *Pattern Recognition and Machine Learning* (free PDF from Microsoft Research) |
| **Murphy** | Murphy, *Probabilistic Machine Learning: An Introduction* (free at probml.github.io) — alternate angle when Bishop is dense |
| **ESL** | Hastie, Tibshirani & Friedman, *The Elements of Statistical Learning* (free PDF) — for trees/boosting |
| **GPML** | Rasmussen & Williams, *Gaussian Processes for Machine Learning* Ch 2 (free PDF) |

## Weekly milestones

### W1 — Linear regression, probabilistically
PRML §3.1; Murphy Ch 11. Least squares as Gaussian MLE; ridge as Gaussian MAP (Stage 2 W3 link); basis functions; the equivalent kernel teaser.
**Build:** `linreg.py` — MLE + ridge, polynomial basis. **Reproduce:** PRML Fig 1.4 (polynomial overfitting).

### W2 — Bias–variance and model selection in practice
PRML §3.2; ESL Ch 7 selections. The decomposition you derived at the Stage 2 gate, now measured; cross-validation done right (no leakage); information criteria at recognition level.
**Build:** bias–variance experiment over 100 resampled datasets at 3 model complexities; K-fold CV from scratch. **Reproduce:** PRML Fig 3.5-style bias/variance curves.

### W3 — Linear classification
PRML Ch 4; Murphy Ch 10. Discriminant vs generative (GDA → logistic as its discriminative twin); softmax regression; IRLS (Stage 2 gate code reused!); decision theory: why predict-the-posterior is optimal under 0–1 loss.
**Build:** softmax regression + GDA; compare decision boundaries. **Reproduce:** PRML Fig 4.5-style boundary plots.

### W4 — Kernels and SVMs
PRML §6.1–6.2, §7.1. Kernel trick from the dual (Stage 2 W6 link); Mercer's condition at statement level; RBF feature-space intuition; max-margin from first principles; support vectors via complementary slackness.
**Build:** kernel ridge regression from scratch; SMO-lite or QP-solver SVM on toy 2D data. **Reproduce:** PRML Fig 7.2-style margin plot.

### W5 — Gaussian processes
PRML §6.4; GPML Ch 2. The week Stage 1 Day 11.4 was built for: GP regression posterior = one application of the Gaussian conditioning formula; kernels as priors over functions; hyperparameters via marginal likelihood (derive the log evidence).
**Build:** full GP regression with RBF kernel: posterior mean + uncertainty bands from scratch. **Reproduce:** GPML Fig 2.2 (samples from prior and posterior).

### W6 — Mixture models and EM
PRML Ch 9. Latent variables; GMM likelihood non-convexity; EM derived properly via the ELBO decomposition `log p(x) = ELBO + KL` — **flag this derivation: it is literally the VAE objective in Stage 4**; E/M steps for GMM in closed form; relation to K-means as hard-EM limit.
**Build:** GMM-EM from scratch with log-sum-exp stabilization. **Reproduce:** PRML Fig 9.8 (EM iterations on Old Faithful).

### W7 — Graphical models
PRML Ch 8. Directed graphs as factorizations (Stage 1 Day 11.1 chain rule, drawn); conditional independence and d-separation; explaining away; message passing at concept level (sum-product on a chain = forward–backward).
**Build:** d-separation checker for small DAGs; exact inference on a 4-node chain by hand and in code.

### W8 — Trees, bagging, boosting
ESL Ch 9.2, 10.1–10.10 selections. CART splitting criteria; why bagging reduces variance (Stage 2 W1 averaging argument); AdaBoost as forward stagewise additive modeling; gradient boosting as GD in function space.
**Build:** decision stump + AdaBoost from scratch; tiny gradient-boosted regressor. **Reproduce:** ESL Fig 10.2 (test error vs boosting rounds).

### W9 — Neural networks as classical ML
PRML Ch 5 (§5.1–5.3, 5.5). MLPs as adaptive basis functions; backprop in Bishop's notation (you own this from Stage 1); regularization: weight decay = Gaussian prior, early stopping; the Jacobian/Hessian sections as bridge to Stage 4.
**Build:** refactor your Stage 1 gate network into a small modular library (Layer/Loss/Optimizer classes) — this becomes your Stage 4 workbench.

### W10 — Consolidation + Gate prep
Re-derive the stage's six core derivations from blank pages (ridge posterior, IRLS, SVM dual + kernel trick, GP posterior, EM/ELBO, gradient boosting as functional GD). Fix whatever creaks.

## 🚪 Stage 3 Gate

1. **Implementations (done along the way):** GMM-EM, GP regression, gradient boosting — all from scratch, each validated against sklearn/GPy outputs on a shared dataset.
2. **Figures:** 3 reproduced textbook figures (PRML 9.8, GPML 2.2, ESL 10.2 or equivalents) side-by-side with the originals.
3. **Derivation defense:** Claude picks 2 of the six core derivations at random; you produce them closed-book and answer follow-up "why" probes (Socratic, interactive).

**Pass bar:** implementations numerically validated; both random derivations correct including the "why" probes.
