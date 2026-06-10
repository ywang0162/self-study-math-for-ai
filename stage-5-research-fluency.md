# Stage 5 — Research Fluency (12 weeks + ongoing) — OUTLINE

> **Status: weekly-milestone outline.** When you pass the Stage 4 gate, tell Claude
> *"expand Stage 5 to full daily detail."*

**Scope:** The math behind theory-flavored AI papers — high-dimensional probability (W1–5), NTK (W6–7), optimal transport (W8–10) — plus the *practice* of reading papers, which from here on is the actual job.
**Structural change:** 4 study days/week on topics + **1 day/week = arXiv paper day**, every week, using the template below. By the gate you'll have read ~12 papers with full derivation checks.

## Primary resources

| Code | Resource |
|---|---|
| **HDP** | Vershynin, *High-Dimensional Probability* (free PDF at his site) |
| **Jacot** | Jacot, Gabriel & Hongler, "Neural Tangent Kernel" (NeurIPS 2018) |
| **COT** | Peyré & Cuturi, *Computational Optimal Transport* (free at arXiv 1803.00567) |
| **Telgarsky** | Telgarsky, *Deep Learning Theory* lecture notes (free) — supporting reference |

## The weekly paper read (every week of Stage 5)

Pick from: current arXiv (cs.LG / stat.ML), or the backlog list you'll maintain in `papers/QUEUE.md`. For each paper create `papers/YYYY-MM-name.md`:

1. **Pass 1 (15 min):** problem, claimed contribution, figures. Write a 3-sentence summary *before* reading details.
2. **Pass 2 (60–90 min):** every equation — derive or annotate. Flag each as ✅ derived / 🔶 verified plausible / ❌ couldn't verify.
3. **Pass 3 (30 min):** the referee questions — What's actually new? What would break it? What experiment is missing? One paragraph each.
4. **Spaced link:** add 2 quiz questions about the paper to your review rotation.

## Weekly milestones

### W1 — Sub-gaussian concentration
HDP §2.1–2.5. Markov/Chebyshev → Chernoff method; sub-gaussian definitions (all equivalent up to constants); **Hoeffding's inequality derived**. Why "test error ≈ train error" claims are all Chernoff bounds in costume.

### W2 — Sub-exponential concentration
HDP §2.6–2.8. Sub-exponential r.v.s; **Bernstein's inequality**; mixtures of tails; application: how many samples to estimate a mean to ±ε (derive the sample-complexity bound).

### W3 — Random vectors in high dimension
HDP §3.1–3.4. Concentration of ‖x‖ around √n; near-orthogonality of random vectors (why high-dim embeddings work at all); Johnson–Lindenstrauss statement + proof sketch.

### W4 — Random matrices
HDP §4.1–4.4 selections. Operator norm of random matrices; covariance estimation sample complexity (n ≳ d log d); connection to why overparameterized models need the data they need.

### W5 — Generalization theory
HDP §8.2–8.3 selections + Telgarsky notes. Uniform convergence; Rademacher complexity; VC dimension; margin bounds — and an honest discussion of why these bounds are vacuous for deep nets yet the *vocabulary* of every theory paper.

### W6 — NTK I
**Jacot paper**, with Telgarsky as backup. Network linearization around init; the NTK as the kernel of GD in function space; derive the NTK for a 1-hidden-layer network by hand (the gate-level exercise of this half).

### W7 — NTK II
Lee et al. 2019 ("Wide Neural Networks ... Linear Models"); Chizat & Bach "lazy training" note. Infinite-width Gaussian-process correspondence (Stage 3 W5 returns); training dynamics as kernel regression; what NTK *fails* to explain (feature learning; μP at reading level).

### W8 — Optimal transport I
COT Ch 2. Monge and Kantorovich formulations; OT as a linear program (Stage 2 duality returns); Wasserstein distances; closed forms: 1-D case and the Gaussian–Gaussian W₂ formula (derive at least the 1-D case).

### W9 — Optimal transport II
COT Ch 4. Entropic regularization; **Sinkhorn's algorithm derived and implemented** (NumPy, ~30 lines); convergence intuition; debiased Sinkhorn divergences at statement level.

### W10 — OT in machine learning
WGAN paper §1–3 (Kantorovich–Rubinstein duality in action); flow matching / rectified flow at reading level (connects back to Stage 4 W9); OT for embedding-space comparisons.

### W11 — Paper sprint I
Two papers this week instead of one, full protocol, chosen adversarially (Claude picks papers slightly outside your comfort zone). Goal: derivation fluency under mild time pressure.

### W12 — Paper sprint II + Gate
One fresh paper for the gate itself.

## 🚪 Stage 5 Gate (= the program's exit exam)

Pick a current arXiv paper (< 3 months old, math-heavy, e.g., a diffusion/transformer-theory/optimization paper):

1. **Full derivation reproduction:** every equation in the main body re-derived in a standalone document; appendix derivations at least verified line-by-line.
2. **Referee report:** strengths, weaknesses, correctness concerns, missing experiments — 1–2 pages, written as if reviewing for a conference.
3. **The test that matters:** explain the paper to Claude playing a skeptical colleague, no notes, including answering "but why does that step hold?" twice.

**Pass bar:** zero hand-waved equations in the reproduction; the referee report identifies at least one substantive (non-cosmetic) limitation.

**After the gate:** the program converts to maintenance mode — weekly paper reads continue, monthly spaced-repetition sweeps over all five stages' checkpoint quizzes.
