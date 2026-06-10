# Stage 4 — Deep Learning: Theory and the Modern Stack (12 weeks) — OUTLINE

> **Status: weekly-milestone outline.** When you pass the Stage 3 gate, tell Claude
> *"expand Stage 4 to full daily detail."*

**Scope:** Training mathematics (W1–2) → architectures (W3–6) → generative models (W7–9) → RL (W10–11) → gate (W12).
**Mode shift:** from here on, primary sources are increasingly *papers*. Each paper week uses the reading protocol: (1) skim for structure, (2) read with every equation re-derived in your notebook, (3) close the paper and re-derive the core result.

## Primary resources

| Code | Resource |
|---|---|
| **GBC** | Goodfellow, Bengio & Courville, *Deep Learning* (free at deeplearningbook.org) |
| **d2l** | *Dive into Deep Learning* (d2l.ai) — runnable counterpart |
| **AIAYN** | Vaswani et al., "Attention Is All You Need" (2017) |
| **AT** | Harvard NLP, *The Annotated Transformer* |
| **KW** | Kingma & Welling, "Auto-Encoding Variational Bayes" (2013) + Doersch's VAE tutorial |
| **DDPM** | Ho et al., "Denoising Diffusion Probabilistic Models" (2020) + Lilian Weng's diffusion blog post |
| **S&B** | Sutton & Barto, *Reinforcement Learning* 2e (free PDF) |

## Weekly milestones

### W1 — Training mathematics
GBC Ch 8 selections; d2l optimization chapter. Initialization math (why variance ~ 2/fan-in: derive it); BatchNorm/LayerNorm equations and gradients; **derive Adam** from first principles (momentum + RMS scaling + bias correction); weight decay vs L2 in adaptive methods.
**Build:** add Adam + LayerNorm to your Stage 3 W9 library; reproduce a "good init vs bad init" loss-curve plot.

### W2 — What deep nets can express and how they train
GBC Ch 6; universal approximation (Cybenko statement + a constructive 1-D proof sketch); depth vs width separations (statement level); loss-landscape facts: saddle points dominate, SGD noise as implicit regularization (empirical view).
**Build:** verify UAT empirically — fit a 1-hidden-layer net of growing width to a wiggly 1-D function; plot approximation error vs width.

### W3 — CNNs and ResNets
d2l CNN chapters; He et al. 2015 (ResNet paper — first full paper read of the stage). Convolution as structured linear map (weight sharing = constrained W matrix); backprop through conv (conv with flipped kernel); the residual trick: gradient flows through identity.
**Build:** conv layer forward+backward from scratch (im2col fine), gradient-checked; train tiny CNN on MNIST subset.

### W4 — Sequence models
d2l RNN chapters; Olah, "Understanding LSTM Networks." BPTT derived; vanishing/exploding gradients as repeated Jacobian products (Stage 1 W7 payoff); LSTM gating as learned gradient highway.
**Build:** char-RNN from scratch on tiny text; demonstrate gradient vanishing empirically (plot gradient norms vs depth).

### W5 — Attention and the Transformer
**AIAYN + AT, line by line.** Scaled dot-product attention (derive the √d_k scaling from variance of dot products of random vectors — Stage 1 W10!); multi-head as subspace projections; positional encodings; the full forward pass with every shape annotated.
**Build:** single attention layer from scratch, gradient-checked; work through AT and reproduce its toy copy task.

### W6 — Transformers II: modern variants + mini-GPT
RoPE paper (Su et al.) §1–3; Kaplan et al. 2020 scaling-laws paper (read for the power-law methodology); KV-cache math; parameter counting (derive the ~12·n_layer·d² rule).
**Build:** nanoGPT-style decoder-only model (~200 lines, your library or PyTorch) on Shakespeare; verify your parameter-count formula against the code.

### W7 — VAEs
**KW + Doersch.** The week Stage 3 W6 set up: ELBO re-derived two ways (Jensen; KL decomposition); reparameterization trick (why you can't backprop through sampling, and how); the closed-form Gaussian KL term (you derived it in Stage 2 W9); β-VAE and posterior collapse as discussion.
**Build:** VAE on MNIST; plot the 2-D latent space; verify the analytic KL term against a Monte Carlo estimate.

### W8 — Diffusion I: DDPM
**DDPM paper + Weng's post.** Forward process closed form `q(x_t|x_0) = N(√ᾱ_t x_0, (1−ᾱ_t)I)` (derive it); the reverse posterior via Bayes (Gaussian conditioning — Stage 1 Day 11.4 again); the variational bound and its collapse to the simple ε-prediction loss — **re-derive the full chain Eq. 3 → Eq. 12 of the paper**.
**Build:** 2-D toy diffusion (Swiss roll): train ε-predictor, sample with ancestral sampling, animate the denoising.

### W9 — Diffusion II: scores and SDEs
Song & Ermon's score-matching view; Song et al. 2021 (SDE paper) §1–3. Score = ∇ log p; denoising score matching ⟺ ε-prediction (derive the equivalence); probability-flow ODE at statement level; classifier-free guidance equation.
**Build:** estimate scores on a 2-D mixture and visualize the vector field against the true score.

### W10 — RL math I
S&B Ch 3–4. MDPs; returns; Bellman expectation/optimality equations (derive both); value/policy iteration with convergence via contraction mapping (γ-contraction proof — short and worth owning).
**Build:** value iteration + policy iteration on a gridworld from scratch; verify the contraction empirically (error vs iteration is geometric).

### W11 — RL math II
S&B Ch 13; Schulman et al. PPO paper §1–3. **Policy gradient theorem derived in full** (log-derivative trick); REINFORCE and its variance problem; baselines (why they don't bias the gradient — prove it); advantage; TRPO intuition → PPO's clipped objective; how RLHF/DPO sit on top (reading-level).
**Build:** REINFORCE with/without baseline on CartPole (or a bandit if no gym): show the variance reduction in gradient-estimate plots.

### W12 — Gate week
Days 1–4: produce the gate artifacts below. Day 5: assessment + retrospective.

## 🚪 Stage 4 Gate

1. **The annotation (centerpiece):** `gate/aiayn-annotated.md` — every equation and every stated tensor shape in "Attention Is All You Need" annotated: each symbol defined, each equation re-derived or justified, each design choice (√d_k, multi-head, PE frequencies) explained in your own words.
2. **Blank-page derivations (closed book):** (a) the ELBO, both routes, + reparameterization gradient; (b) DDPM: forward closed form → variational bound → simple loss.
3. **Quick oral:** Claude probes 5 random spots in your annotation ("why this scale factor?", "what breaks without this term?").

**Pass bar:** annotation complete with no hand-waved equations; both derivations correct; ≥ 4/5 oral probes answered.
