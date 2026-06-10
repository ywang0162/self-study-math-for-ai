# Stage 1 — Core Foundations (12 weeks)

**Scope:** Linear algebra (W1–5) → Multivariable calculus (W6–8) → Probability (W9–12)
**Gate:** Derive backprop for a 2-layer network by hand, implement it in NumPy, verify against finite differences, plus a closed-book mini-exam.

## Primary resources (all free)

| Code | Resource |
|---|---|
| **MML** | *Mathematics for Machine Learning*, Deisenroth, Faisal & Ong — [mml-book.github.io](https://mml-book.github.io) (free PDF) |
| **3B1B** | 3Blue1Brown, *Essence of Linear Algebra* (YouTube playlist, ~15 episodes) |
| **Strang** | MIT 18.06 Linear Algebra, Gilbert Strang (OCW video lectures) |
| **P&H** | Parr & Howard, *The Matrix Calculus You Need For Deep Learning* — [explained.ai/matrix-calculus](https://explained.ai/matrix-calculus/) |
| **BH** | Blitzstein & Hwang, *Introduction to Probability* — free at [stat110.net](https://stat110.net); lectures: Harvard Stat 110 (YouTube) |
| **CS231n** | Stanford CS231n notes on backpropagation — cs231n.github.io/optimization-2 |

**Session anatomy (90 min):** 10 min review quiz → ~35 min resource → ~40 min "Do" task → 5 min daily quiz.
Reviews are listed per day as `D<week>.<day> (interval)`. Quiz answers are in the collapsed **Answer key** under each quiz — attempt first.

---

# Week 0 — Start Here (one-time, ~45 min)

Do this once before Day 1.1. It removes the two silent blockers — unfamiliar notation and a missing Python setup — so the real sessions never stall on logistics.

### 0.1 — The notation you'll meet (bookmark, don't memorize)

Every symbol below gets properly *taught* when its week arrives. This table exists so a strange squiggle never stops you; come back to it whenever one does.

| Symbol | Read it aloud as | First taught |
|---|---|---|
| `ℝ`, `ℝⁿ` | "the real numbers"; "real n-dimensional space" (lists of n numbers) | W1 |
| `x ∈ S` | "x is an element of the set S" | W1 |
| `{x : condition}` | "the set of all x such that …" | W1 |
| `v = (v₁, …, vₙ)` | a vector — an ordered list of n numbers | W1 |
| `Σᵢ aᵢ` | "the sum of the aᵢ" | W1 |
| `A ∈ ℝ^{m×n}` | "A is an m-by-n matrix" (m rows, n columns) | W1 |
| `xᵀ`, `Aᵀ` | "x transpose" — flip rows ↔ columns | W1 |
| `‖x‖` | "the norm (length) of x" | W3 |
| `⟨x, y⟩` or `x·y` | "the inner (dot) product of x and y" | W3 |
| `∂f/∂x`, `∇f` | "partial derivative"; "gradient of f" | W6 |
| `⊙` | elementwise product (multiply matching entries) | W7 |
| `⟺`, "iff" | "if and only if" — each side implies the other | everywhere |
| `P(A∣B)` | "probability of A given B" | W9 |
| `X ~ N(μ, σ²)` | "X is distributed as a normal with mean μ, variance σ²" | W9–10 |
| `E[X]`, `Var(X)` | "expected value"; "variance" | W10 |
| i.i.d. | "independent and identically distributed" | W12 |
| `argmax_x f(x)` | "the x that maximizes f" (the location, not the value) | W12 |

### 0.2 — Background self-check

You need surprisingly little, but you do need these. Check honestly:

- [ ] **Single-variable derivatives + chain rule** — you can compute `d/dx e^{2x}` and `d/dx ln(x² + 1)` without looking anything up. *Rusty? → 3B1B "Essence of Calculus" eps. 1–4 (one evening).*
- [ ] **Functions as objects** — `f: A → B` reads "f maps things in A to things in B" and feels normal.
- [ ] **Summation manipulation** — you can expand and reindex `Σᵢ₌₁ⁿ (aᵢ + b)`.
- [ ] *(Helpful, not required)* you've seen a matrix before. Weeks 1–2 rebuild matrices from zero regardless.

Two or more unchecked → spend 1–2 days on the refreshers **before** Day 1.1. The schedule has no clock; nothing runs away.

### 0.3 — Tooling (15 min)

```
cd /Users/yitaowang/self-study-math-for-ai
python3 -m venv .venv && source .venv/bin/activate
pip install numpy matplotlib scikit-learn
mkdir -p labs gate papers
python3 -c "import numpy as np; print(np.linalg.matrix_rank(np.eye(3)))"   # prints 3 → you're set
```

Day-5 labs go in `labs/`, gate artifacts in `gate/`. (scikit-learn is only ever used for loading datasets and checking answers — never for the actual fitting.)

### 0.4 — How to study math (read once, it's the whole method)

1. **Struggle first.** 15–20 minutes of being stuck on a problem *is the learning*; only then open the answer key. Reading solutions feels like progress and isn't.
2. **"I followed it" ≠ "I can produce it."** Every derivation marked "derive" means: close the book, blank page, reproduce. If you can't, that's tomorrow's first review item.
3. **Say symbols aloud.** If you can't read an equation as an English sentence, you don't own it yet — go back one step, not zero steps.
4. **Score honestly.** The quizzes are retrieval practice — the score is information for scheduling reviews, not a grade. A wrong answer logged is worth more than a right answer fudged.

---

# PART I · LINEAR ALGEBRA (Weeks 1–5)

The language everything else is written in. Arc: vectors → solving systems → geometry (projections) → eigenvalues → SVD/PCA, where all of it pays off at once.

# Week 1 — Vectors, span, independence, and matrices as maps

**Milestone:** You can decide whether vectors are independent, find coordinates in any basis, and explain a matrix as a linear map acting on basis vectors.

> **📍 Week 1 at a glance**
> **Builds on:** nothing past high-school vectors — this is the ground floor.
> **New ideas:** vector space · span · linear independence · basis · dimension · matrix-as-map.
> **In AI:** every embedding, weight matrix, and gradient you will ever meet is a vector or map in ℝⁿ.
> **Feeling lost?** Watch 3B1B eps. 1–3 *before* MML, not after — the book formalizes what the videos make visual.

### Day 1.1 — What is a vector? Vector spaces
**Resource:** MML §2.4 (Vector Spaces); 3B1B ep. 1 "Vectors, what even are they?"
**Do:** Verify the vector-space axioms for ℝⁿ and for polynomials of degree ≤ 2. Then find which axiom fails for: (a) `{x ∈ ℝ² : x₁ ≥ 0}`, (b) vectors with integer entries under real scalar multiplication. Write your reasoning in a notes file.
**Quiz:**
1. Which is a vector space over ℝ: (a) the half-plane `{x ∈ ℝ² : x₁ ≥ 0}`, (b) the line `{(t, 2t) : t ∈ ℝ}`, (c) the shifted line `{(t, 2t + 1) : t ∈ ℝ}`?
2. Compute `2u − 3v` for `u = (1,2)`, `v = (3,−1)`.
3. Why must every vector space contain a zero vector?
4. Name three objects in ML that are modeled as vectors.

<details><summary>Answer key</summary>

1. Only (b). (a) isn't closed under multiplying by −1 (it flips out of the half-plane); (c) doesn't contain **0** = (0,0), and adding two of its points falls off the line.
2. `(2−9, 4+3) = (−7, 7)`.
3. Closure under scalar multiplication: `0·v` must be in the space, and `0·v = 0`.
4. E.g., data points / feature vectors, model parameters, gradients, word embeddings.
</details>

**Review (10 min):** — (first day; instead, skim the Stage 1 roadmap)

### Day 1.2 — Linear combinations, span, linear independence
**Resource:** MML §2.5 (Linear Independence); 3B1B ep. 2 "Linear combinations, span, and basis vectors"
**Do:** MML Exercises 2.1–2.5 region: test independence of three given vector sets by solving `c₁v₁ + c₂v₂ + c₃v₃ = 0` by hand. Prove: if one vector is a linear combination of the others, the set is dependent.
**Quiz:**
1. Are `(1,2,3), (4,5,6), (7,8,9)` linearly independent?
2. What is span`{(1,0,0), (0,1,0)}` in ℝ³?
3. What is the maximum number of linearly independent vectors in ℝⁿ?
4. True/false: any set containing the zero vector is linearly dependent.

<details><summary>Answer key</summary>

1. No: `2·(4,5,6) − (1,2,3) = (7,8,9)`, so they're dependent.
2. The x–y plane: all vectors of the form `(a, b, 0)`.
3. `n`.
4. True: `1·0 + 0·(everything else) = 0` is a nontrivial combination.
</details>

**Review (10 min):** D1.1 (1-day)

### Day 1.3 — Basis, dimension, coordinates
**Resource:** MML §2.6.1–2.6.2 (Basis and Rank — basis part)
**Do:** Find a basis for `{x ∈ ℝ³ : x₁ + x₂ + x₃ = 0}`. Express `(3,5)` in the basis `{(1,1), (1,−1)}` by solving a small system. Note: changing basis = describing the same vector in a different coordinate system (this is what "embedding spaces" are).
**Quiz:**
1. Find the coordinates of `(3,5)` in the basis `b₁ = (1,1)`, `b₂ = (1,−1)`.
2. What is the dimension of `{x ∈ ℝ³ : x₁ + x₂ + x₃ = 0}`?
3. Is a basis unique? Is the dimension?
4. A 768-dim word embedding lives in which space, and what does choosing a basis mean for it?

<details><summary>Answer key</summary>

1. Solve `a + b = 3`, `a − b = 5` → `a = 4, b = −1` → coordinates `(4, −1)`.
2. 2 (one linear constraint in ℝ³ removes one dimension).
3. Basis: no, many choices. Dimension: yes — every basis has the same size.
4. ℝ⁷⁶⁸; a basis is a coordinate system — the same embedding has different numbers in different bases.
</details>

**Review (10 min):** D1.2 (1-day)

### Day 1.4 — Matrices and matrix multiplication as composition
**Resource:** MML §2.2 (Matrices), §2.7.1 (Matrix Representation of Linear Mappings); 3B1B eps. 3–4
**Do:** Compute two 2×2 products by hand both ways to see `AB ≠ BA`. Then verify on one example that the matrix of "rotate 90° then reflect across x-axis" equals the product of the two matrices. Key view: **column j of A = image of basis vector eⱼ**, and `Av = v₁a₁ + v₂a₂ + …` (combination of columns).
**Quiz:**
1. `A` is 3×2 and `B` is 2×4. What are the shapes of `AB` and `BA`?
2. Compute `Av` for `A = [[2,0],[1,3]]`, `v = (1,2)`.
3. Is matrix multiplication commutative? Associative?
4. What linear map is `A = [[0,−1],[1,0]]`?

<details><summary>Answer key</summary>

1. `AB` is 3×4; `BA` is undefined (4 ≠ 3).
2. `(2·1+0·2, 1·1+3·2) = (2, 7)`.
3. Not commutative in general; yes associative: `(AB)C = A(BC)`.
4. Rotation by 90° counterclockwise (e₁ ↦ (0,1), e₂ ↦ (−1,0)).
</details>

**Review (10 min):** D1.3 (1-day) · D1.1 (3-day)

### Day 1.5 — Lab + Checkpoint 1
**Resource:** your editor + NumPy
**Do (lab):** In a notebook/script `labs/w01_vectors.py`:
1. Implement `matvec(A, v)` using the column-combination view (no `@`); check against `A @ v`.
2. Test linear independence numerically with `np.linalg.matrix_rank` on the Day 1.2 vector sets.
3. Check whether `b` is in span of given columns by solving least squares and checking the residual.

**Checkpoint quiz 1 (10 questions; log score in MASTER-TRACKER):**
1. State the formal definition of linear independence.
2. Is `{(1,1,0), (0,1,1), (1,0,−1)}` independent?
3. Find coordinates of `(2,3)` in basis `{(2,0), (1,1)}`.
4. dim span`{(1,2,3), (2,4,6), (1,0,0)}` = ?
5. Write the 2×2 rotation-by-θ matrix.
6. If `T: ℝⁿ → ℝᵐ` is linear, its matrix has what shape?
7. True/false: `(AB)C = A(BC)`; true/false: `AB = BA`.
8. Why are polynomials of degree ≤ 2 a vector space, and what is its dimension?
9. Express `Av` in terms of the columns `a₁, a₂` of `A` and entries of `v`.
10. True/false: if `Ax = 0` only for `x = 0`, the columns of `A` are independent.

<details><summary>Checkpoint 1 answer key</summary>

1. `c₁v₁ + … + cₖvₖ = 0` only for `c₁ = … = cₖ = 0`.
2. No: `(1,1,0) − (0,1,1) − (1,0,−1) = (0,0,0)` — dependent.
3. `2a + b = 2`, `b = 3` → `a = −1/2` → `(−1/2, 3)`.
4. 2 (first two are parallel).
5. `[[cos θ, −sin θ], [sin θ, cos θ]]`.
6. `m × n`.
7. True; false in general.
8. Closed under addition/scaling, contains 0; dimension 3 (basis `1, x, x²`).
9. `Av = v₁a₁ + v₂a₂`.
10. True — that's exactly independence of columns.
</details>

**Review (10 min):** D1.4 (1-day) · D1.2 (3-day)

---

# Week 2 — Linear systems, rank, and the four fundamental subspaces

**Milestone:** You can solve any small linear system by hand, compute rank/null space, and state rank–nullity with the geometry behind it.

> **📍 Week 2 at a glance**
> **Builds on:** W1 — "independent columns" becomes "pivots in every column"; matrix-as-map becomes solving `Ax = b`.
> **New ideas:** Gaussian elimination · inverse · rank · null space · the four fundamental subspaces.
> **In AI:** rank is the information-capacity of a linear layer — it's the entire idea behind LoRA fine-tuning.
> **Feeling lost?** Strang's lectures 2–3 are the gentlest elimination walkthrough ever recorded; watch before reading.

### Day 2.1 — Systems of equations & Gaussian elimination
**Resource:** MML §2.1, §2.3 (Solving Systems of Linear Equations); Strang Lec 2
**Do:** Solve two 3×3 systems by hand to row-echelon form: one with a unique solution, one with a free variable. Mark pivot vs. free variables; write the general solution as particular + null-space part.
**Quiz:**
1. Solve `x + y = 3`, `2x − y = 0`.
2. What are the three possible solution counts for a linear system, and what determines them?
3. Name the three elementary row operations. What do they preserve?
4. A consistent system has more unknowns than equations. How many solutions?

<details><summary>Answer key</summary>

1. `x = 1, y = 2`.
2. 0 (inconsistent), 1 (full-rank square case), or infinitely many (free variables); determined by rank vs. augmented rank vs. number of unknowns.
3. Swap rows, scale a row by nonzero scalar, add a multiple of one row to another. They preserve the solution set.
4. Infinitely many — at least one free variable must exist.
</details>

**Review (10 min):** D1.5 (1-day) · D1.3 (3-day) · D1.1 (1-week)

### Day 2.2 — Inverses and elementary matrices
**Resource:** MML §2.2.2 (Inverse and Transpose); Strang Lec 3
**Do:** Compute the inverse of a 2×2 and a 3×3 via Gauss–Jordan `[A | I] → [I | A⁻¹]`. List 4 equivalent conditions for invertibility. Note why production code calls `solve(A, b)` instead of `inv(A) @ b`.
**Quiz:**
1. Invert `[[2,1],[1,1]]`.
2. Expand `(AB)⁻¹`.
3. Give three equivalent characterizations of "A is not invertible."
4. Why is computing `A⁻¹b` via the explicit inverse discouraged numerically?

<details><summary>Answer key</summary>

1. det = 1 → `[[1,−1],[−1,2]]`.
2. `B⁻¹A⁻¹` (order reverses).
3. det A = 0; columns dependent; null space nontrivial; rank < n; `Ax = b` not solvable for some b.
4. More flops and worse rounding error than factor-and-solve (LU); `solve` is faster and more stable.
</details>

**Review (10 min):** D2.1 (1-day) · D1.4 (3-day) · D1.2 (1-week)

### Day 2.3 — Column space, null space, rank
**Resource:** MML §2.7.3 (Image and Kernel); Strang Lec 6
**Do:** For `A = [[1,2,0,1],[2,4,1,4],[3,6,1,5]]`: row-reduce, find a basis for the column space and the null space, and verify dim C(A) + dim N(A) = 4.
**Quiz:**
1. Find the null space of `[[1,2],[2,4]]`.
2. Give two equivalent definitions of rank.
3. For `A` of shape m×n, what bounds rank(A)?
4. Complete: `Ax = b` is solvable iff `b` ∈ ______.

<details><summary>Answer key</summary>

1. span`{(−2, 1)}` — dimension 1.
2. dim of column space = number of pivots = dim of row space.
3. rank ≤ min(m, n).
4. the column space C(A).
</details>

**Review (10 min):** D2.2 (1-day) · D1.5 (3-day) · D1.3 (1-week)

### Day 2.4 — Four fundamental subspaces & rank–nullity
**Resource:** Strang Lec 10 (The Four Fundamental Subspaces); MML §2.7.3
**Do:** For the Day 2.3 matrix, compute dimensions of all four subspaces — C(A), N(A), C(Aᵀ), N(Aᵀ) — and verify row space ⊥ null space by direct dot products of your basis vectors.
**Quiz:**
1. State rank–nullity.
2. A is 5×7 with rank 3. Give dims of all four subspaces.
3. Why is the row space orthogonal to the null space?
4. A LoRA update is `ΔW = ABᵀ` with `A ∈ ℝ^{d×r}`, `B ∈ ℝ^{d×r}`, r ≪ d. What is rank(ΔW) at most, and why is that the whole point?

<details><summary>Answer key</summary>

1. rank(A) + dim N(A) = n (number of columns).
2. dim C(A) = 3, dim N(A) = 7−3 = 4, dim C(Aᵀ) = 3, dim N(Aᵀ) = 5−3 = 2.
3. `Ax = 0` says every row dots to zero with x — so each row (and any combination) ⊥ every null-space vector.
4. rank ≤ r. The update is constrained to an r-dimensional "direction budget," which is the parameter-efficiency trick.
</details>

**Review (10 min):** D2.3 (1-day) · D2.1 (3-day) · D1.4 (1-week)

### Day 2.5 — Lab + Checkpoint 2
**Do (lab):** `labs/w02_elimination.py`:
1. Implement Gaussian elimination with partial pivoting; solve a random 5×5 system; compare to `np.linalg.solve` (agreement ~1e-12).
2. Build a rank-2 matrix as an outer-product sum `u₁v₁ᵀ + u₂v₂ᵀ` (8×8), confirm `matrix_rank` = 2; add `1e-10` noise and see what happens to the rank — then look at `np.linalg.svd` singular values to understand "numerical rank."

**Checkpoint quiz 2:**
1. Solve: `x + 2y − z = 1`, `2x + 4y − 2z = 2`, `x + y + z = 4`. Describe ALL solutions.
2. Invert `[[1,2],[3,4]]`.
3. Define rank three ways.
4. A is 4×6 with rank 4. dim N(A)? Is `Ax = b` solvable for every b ∈ ℝ⁴?
5. True/false: a square matrix is invertible iff it has full rank.
6. How is an elementary row operation expressed as a matrix product?
7. Why partial pivoting?
8. What theorem says dim(row space) = dim(column space)?
9. If `Ax = b` and `Ay = b`, where does `x − y` live? What's the structure of the general solution?
10. `ΔW = ABᵀ`, A and B both d×r: max rank of ΔW?

<details><summary>Checkpoint 2 answer key</summary>

1. Eq2 = 2×Eq1 (redundant). From Eq1: `x = 1 − 2y + z`; sub into Eq3: `1 − y + 2z = 4` → `y = 2z − 3`, `x = 7 − 3z`. Solutions: `(7−3t, 2t−3, t)` for all t — infinitely many.
2. det = −2 → `[[−2, 1], [3/2, −1/2]]`.
3. Number of pivots; dim of column space; dim of row space.
4. dim N(A) = 2. Yes — rank 4 = m means C(A) = ℝ⁴ (onto).
5. True.
6. Left-multiplication by an elementary matrix.
7. Avoid dividing by tiny pivots → numerical stability.
8. The rank theorem (row rank = column rank).
9. `x − y ∈ N(A)`; general solution = one particular solution + anything in N(A).
10. r.
</details>

**Review (10 min):** D2.4 (1-day) · D2.2 (3-day) · D1.5 (1-week)

---

# Week 3 — Norms, inner products, projections, least squares

**Milestone:** You can project onto any subspace, run Gram–Schmidt, and derive the least-squares solution from geometry.

> **📍 Week 3 at a glance**
> **Builds on:** W1 vectors (combinations) and W2 column space (least squares lives inside it).
> **New ideas:** norm · inner product · angle & orthogonality · projection · Gram–Schmidt · least squares.
> **In AI:** cosine similarity between embeddings, and linear regression — which is *literally* an orthogonal projection.
> **Feeling lost?** 3B1B ep. 9 (dot products) first; the geometry makes the algebra obvious.

### Day 3.1 — Norms and inner products
**Resource:** MML §3.1–3.3 (Norms; Inner Products; Lengths and Distances)
**Do:** Compute ℓ₁/ℓ₂/ℓ∞ norms for a few vectors and sketch their unit balls in ℝ². Work through the Cauchy–Schwarz proof in MML (the quadratic-in-t argument) and re-derive it yourself with the book closed.
**Quiz:**
1. For `x = (3, −4)`: `‖x‖₁`, `‖x‖₂`, `‖x‖∞`?
2. State the three norm axioms.
3. When does `⟨x, y⟩ = xᵀAy` define a valid inner product?
4. State Cauchy–Schwarz. What does equality mean geometrically?

<details><summary>Answer key</summary>

1. 7, 5, 4.
2. Positive definiteness (`‖x‖ = 0 ⟺ x = 0`), absolute homogeneity (`‖λx‖ = |λ|‖x‖`), triangle inequality.
3. Iff A is symmetric positive definite.
4. `|⟨x,y⟩| ≤ ‖x‖·‖y‖`; equality iff x, y are parallel (linearly dependent).
</details>

**Review (10 min):** D2.5 (1-day) · D2.3 (3-day) · D2.1 (1-week)

### Day 3.2 — Angles, orthogonality, orthonormal bases
**Resource:** MML §3.4–3.5 (Angles and Orthogonality; Orthonormal Basis)
**Do:** Compute angles between vector pairs. Prove: if `{b₁,…,bₙ}` is orthonormal then `x = Σᵢ ⟨x, bᵢ⟩ bᵢ` (coordinates are free — just dot products). Compute cosine similarity between three "embedding" vectors you make up and rank them.
**Quiz:**
1. Angle between `(1,0)` and `(1,1)`?
2. Define an orthogonal matrix. What two geometric properties does it preserve?
3. Why is cosine similarity, not Euclidean distance, the default for comparing embeddings?
4. If `Q` is orthogonal, what is `Q⁻¹`?

<details><summary>Answer key</summary>

1. cos θ = 1/√2 → 45°.
2. Square with `QᵀQ = I` (orthonormal columns); preserves lengths and angles (hence inner products).
3. It's scale-invariant — it measures direction agreement; embedding magnitude often varies with frequency/length rather than meaning.
4. `Qᵀ`.
</details>

**Review (10 min):** D3.1 (1-day) · D2.4 (3-day) · D2.2 (1-week)

### Day 3.3 — Orthogonal projections
**Resource:** MML §3.8 (Orthogonal Projections) — line case then general subspace
**Do:** Derive the projection onto a line span{u} from scratch (minimize `‖x − λu‖²`). Then derive the general projection matrix `P = B(BᵀB)⁻¹Bᵀ` for a subspace with basis matrix B. Verify `P² = P` algebraically.
**Quiz:**
1. Project `(3,4)` onto span`{(1,0)}`.
2. For a **unit** vector u, what is the projection matrix onto span{u}?
3. What two algebraic properties characterize an orthogonal projection matrix?
4. What is the geometric relationship between `x − Px` and the subspace?

<details><summary>Answer key</summary>

1. `(3, 0)`.
2. `P = uuᵀ`.
3. Idempotent (`P² = P`) and symmetric (`Pᵀ = P`).
4. The residual `x − Px` is orthogonal to the subspace — that's what makes Px the closest point.
</details>

**Review (10 min):** D3.2 (1-day) · D2.5 (3-day) · D2.3 (1-week)

### Day 3.4 — Gram–Schmidt, QR, and least squares
**Resource:** MML §3.8.4; Strang Lec 16–17 (projections, least squares, Gram–Schmidt)
**Do:** Run Gram–Schmidt by hand on `{(1,1,0), (1,0,1), (0,1,1)}`. Then the key derivation of the week: **least squares**. Start from "minimize `‖Ax − b‖²`", argue the minimizer makes the residual ⊥ C(A), and land on the normal equations `AᵀA x̂ = Aᵀb`. This pattern (project data onto model space) is linear regression.
**Quiz:**
1. Gram–Schmidt on `(1,1)` then `(1,0)`: what orthonormal pair results?
2. Write the normal equations and say in one sentence where they come from.
3. Why is the least-squares fit exactly a projection of b? Onto what?
4. When is `AᵀA` invertible?

<details><summary>Answer key</summary>

1. `q₁ = (1,1)/√2`; `v₂ = (1,0) − ½(1,1) = (½,−½)` → `q₂ = (1,−1)/√2`.
2. `AᵀA x̂ = Aᵀb`; from requiring the residual `b − Ax̂` ⊥ every column of A.
3. `Ax̂` is the closest point to b inside the column space C(A) — orthogonal projection of b onto C(A).
4. Iff A has full column rank (independent columns).
</details>

**Review (10 min):** D3.3 (1-day) · D3.1 (3-day) · D2.4 (1-week)

### Day 3.5 — Lab + Checkpoint 3
**Do (lab):** `labs/w03_leastsq.py`:
1. Implement `gram_schmidt(V)` returning Q; verify `QᵀQ ≈ I`.
2. Generate noisy data `y = 3x − 2 + ε`; fit a line via your own normal equations; plot data + fit.
3. Fit a degree-9 polynomial to 12 points via normal equations vs `np.linalg.lstsq` — print the condition number of `AᵀA` and observe why QR-based lstsq is preferred.

**Checkpoint quiz 3:**
1. Compute `‖x‖₁, ‖x‖₂, ‖x‖∞` for `x = (1, −2, 2)`.
2. State Cauchy–Schwarz and the triangle inequality; which implies which here?
3. Angle between `(1, 1, 0)` and `(0, 1, 1)`?
4. Projection matrix onto span{(1,2)} (not unit!) — compute it.
5. Why is `P = B(BᵀB)⁻¹Bᵀ` idempotent? Show in one line.
6. Run Gram–Schmidt on `(2,0), (1,1)`.
7. Derive the normal equations in ≤ 3 lines.
8. `Q` orthogonal: what is `‖Qx‖` relative to `‖x‖`? Prove in one line.
9. Why can normal equations be numerically dangerous for ill-conditioned A?
10. In linear regression `y ≈ Xw`, what geometric object is the vector of fitted values `Xŵ`?

<details><summary>Checkpoint 3 answer key</summary>

1. 5, 3, 2.
2. C–S: `|⟨x,y⟩| ≤ ‖x‖‖y‖`; triangle: `‖x+y‖ ≤ ‖x‖+‖y‖`. C–S is used to prove the triangle inequality.
3. cos θ = 1/(√2·√2) = 1/2 → 60°.
4. `P = (1/5)·[[1,2],[2,4]]` (uuᵀ/uᵀu with u = (1,2)).
5. `P² = B(BᵀB)⁻¹(BᵀB)(BᵀB)⁻¹Bᵀ = B(BᵀB)⁻¹Bᵀ = P`.
6. `q₁ = (1,0)`; `v₂ = (1,1) − 1·(1,0) = (0,1)` → `q₂ = (0,1)`.
7. Minimize `‖Ax−b‖²`; at the min the residual is ⊥ C(A): `Aᵀ(b − Ax̂) = 0` → `AᵀAx̂ = Aᵀb`.
8. Equal: `‖Qx‖² = xᵀQᵀQx = xᵀx = ‖x‖²`.
9. cond(AᵀA) = cond(A)² — squaring the condition number amplifies rounding error.
10. The orthogonal projection of y onto the column space of X.
</details>

**Review (10 min):** D3.4 (1-day) · D3.2 (3-day) · D2.5 (1-week)

---

# Week 4 — Determinants, eigenvalues, symmetric & PSD matrices

**Milestone:** You can compute eigen-pairs, diagonalize, state the spectral theorem, and test positive (semi)definiteness three ways.

> **📍 Week 4 at a glance**
> **Builds on:** W2 null spaces (eigenvectors are found *as* null-space vectors of `A − λI`) and W3 orthogonality (the spectral theorem's punchline).
> **New ideas:** determinant · eigenvalues/eigenvectors · diagonalization · spectral theorem · positive (semi)definite matrices.
> **In AI:** covariance matrices, Hessians, and why some directions in a loss landscape are steep and others flat.
> **Feeling lost?** 3B1B eps. 6 and 14 give the pictures; compute the 2×2 examples by hand until the mechanics are boring.

### Day 4.1 — Determinant and trace
**Resource:** MML §4.1 (Determinant and Trace); 3B1B ep. 6 "The determinant"
**Do:** Compute a 3×3 determinant two ways (cofactor expansion; row-reduce and multiply pivots). Verify `det(AB) = det(A)det(B)` on a 2×2 example. Internalize: det = signed volume scaling factor of the linear map.
**Quiz:**
1. `det [[2,1],[3,4]]`?
2. Express `det(AB)`, `det(Aᵀ)`, `det(A⁻¹)`, `det(cA)` for A n×n.
3. Geometric meaning of `det A = 0`?
4. Two facts connecting trace and det to eigenvalues?

<details><summary>Answer key</summary>

1. 8 − 3 = 5.
2. `det A · det B`; `det A`; `1/det A`; `cⁿ det A`.
3. The map squashes space to a lower dimension (volume → 0; columns dependent).
4. trace = Σλᵢ; det = Πλᵢ.
</details>

**Review (10 min):** D3.5 (1-day) · D3.3 (3-day) · D3.1 (1-week)

### Day 4.2 — Eigenvalues and eigenvectors
**Resource:** MML §4.2 (Eigenvalues and Eigenvectors); 3B1B ep. 14
**Do:** Compute eigen-pairs of `[[2,1],[1,2]]` and `[[0,1],[1,0]]` by hand (characteristic polynomial → eigenvalues → null-space for eigenvectors). One 3×3 with an obvious eigenvector (e.g., a row-stochastic matrix and the all-ones vector).
**Quiz:**
1. Define eigenvector/eigenvalue. Why must the defining equation have a nonzero v?
2. Eigen-pairs of `[[0,1],[1,0]]`?
3. If `(λ, v)` is an eigen-pair of A, what are the eigen-pairs of `A²` and `A − cI`?
4. Why do eigenvalues of a matrix sum to its trace (no proof — just state the link via characteristic polynomial)?

<details><summary>Answer key</summary>

1. `Av = λv`, `v ≠ 0` (else every λ works trivially). v's direction is preserved by the map.
2. λ = 1 with `(1,1)`; λ = −1 with `(1,−1)`.
3. `(λ², v)` and `(λ − c, v)` — same eigenvector.
4. Coefficients of char. poly. `det(A − λI)` encode trace (λⁿ⁻¹ coefficient) and det (constant term).
</details>

**Review (10 min):** D4.1 (1-day) · D3.4 (3-day) · D3.2 (1-week)

### Day 4.3 — Diagonalization and the spectral theorem
**Resource:** MML §4.4 (Eigendecomposition and Diagonalization)
**Do:** Diagonalize `A = [[2,1],[1,2]]` as `PDP⁻¹` and compute `A⁵` via `PD⁵P⁻¹`. Show `[[1,1],[0,1]]` cannot be diagonalized (only one eigenvector). State the spectral theorem for symmetric matrices and check it on A (eigenvectors orthogonal!).
**Quiz:**
1. When is an n×n matrix diagonalizable?
2. Why is computing `A^k` cheap once you have `A = PDP⁻¹`?
3. State the spectral theorem.
4. Verify: for `A = [[2,1],[1,2]]`, eigenvectors `(1,1)` and `(1,−1)` — what is special about them, and which theorem promised it?

<details><summary>Answer key</summary>

1. When it has n linearly independent eigenvectors (always true if n distinct eigenvalues; always true if symmetric).
2. `A^k = PD^kP⁻¹` and `D^k` just powers the diagonal.
3. Every real symmetric matrix has real eigenvalues and an **orthonormal** eigenbasis: `A = QΛQᵀ` with Q orthogonal.
4. They're orthogonal (`(1,1)·(1,−1) = 0`); the spectral theorem promised it since A is symmetric.
</details>

**Review (10 min):** D4.2 (1-day) · D3.5 (3-day) · D3.3 (1-week)

### Day 4.4 — Positive (semi)definite matrices and quadratic forms
**Resource:** MML §3.2.3 (Symmetric, Positive Definite Matrices); Strang Lec 27 (positive definite matrices)
**Do:** Prove `AᵀA` is always PSD (one line). Check `[[2,1],[1,2]]` is PD three ways: eigenvalues, pivots, and `xᵀAx` as a sum of squares. Sketch the quadratic form surfaces for a PD, an indefinite, and a PSD-singular 2×2. Meet the Rayleigh quotient `xᵀAx / xᵀx`.
**Quiz:**
1. Define PSD and PD for symmetric A.
2. Why is every covariance matrix PSD?
3. One-line proof that `AᵀA` is PSD.
4. Over unit vectors, what are max and min of `xᵀAx` (A symmetric) and where are they attained?

<details><summary>Answer key</summary>

1. PSD: `xᵀAx ≥ 0` ∀x; PD: `xᵀAx > 0` ∀x ≠ 0.
2. `xᵀ Cov(X) x = Var(xᵀX) ≥ 0` — variances can't be negative.
3. `xᵀAᵀAx = ‖Ax‖² ≥ 0`.
4. Max = λ_max at the top eigenvector; min = λ_min at the bottom eigenvector (Rayleigh quotient).
</details>

**Review (10 min):** D4.3 (1-day) · D4.1 (3-day) · D3.4 (1-week)

### Day 4.5 — Lab + Checkpoint 4
**Do (lab):** `labs/w04_eigen.py`:
1. Implement **power iteration**; recover the top eigen-pair of a random symmetric matrix; compare with `np.linalg.eigh`.
2. Plot contour lines of `xᵀAx` for a PD and an indefinite A; overlay eigenvector directions — see that eigenvectors are the axes of the ellipses.

**Checkpoint quiz 4:**
1. `det [[1,2,0],[0,3,1],[2,0,1]]`?
2. Eigen-pairs of `[[3,1],[1,3]]`?
3. If A has eigenvalues 2 and 5: trace? det? eigenvalues of A⁻¹?
4. Why is `[[1,1],[0,1]]` not diagonalizable?
5. State the spectral theorem and name the two properties it gives that general matrices lack.
6. Test `[[1,2],[2,1]]` for definiteness.
7. Prove `AᵀA` PSD.
8. What does power iteration converge to, and what controls the rate?
9. For symmetric A, max of `xᵀAx` subject to `‖x‖ = 1`?
10. Covariance matrix with eigenvalues (9, 1): describe the data cloud shape.

<details><summary>Checkpoint 4 answer key</summary>

1. Expand along column 1: `1·(3·1−1·0) − 0 + 2·(2·1−0·3) = 3 + 2·2 = 7`.
2. λ = 4 with `(1,1)`; λ = 2 with `(1,−1)`.
3. trace 7; det 10; eigenvalues of A⁻¹ are 1/2 and 1/5.
4. λ = 1 (twice) but its eigenspace is only 1-dimensional (only `(1,0)` direction) — fewer than 2 independent eigenvectors.
5. `A = QΛQᵀ`: all eigenvalues **real** and eigenvectors can be chosen **orthonormal**.
6. Eigenvalues 3 and −1 → indefinite.
7. `xᵀ(AᵀA)x = ‖Ax‖² ≥ 0` for all x.
8. The eigenvector of the largest-|λ| eigenvalue; rate governed by the gap ratio `|λ₂/λ₁|`.
9. λ_max(A).
10. An elongated ellipse: 3× longer (√9 vs √1 std devs) along the top eigenvector's direction.
</details>

**Review (10 min):** D4.4 (1-day) · D4.2 (3-day) · D3.5 (1-week)

---

# Week 5 — SVD and PCA (the payoff week)

**Milestone:** You can state and use the SVD, prove the best rank-k approximation property informally, and derive PCA from two perspectives.

> **📍 Week 5 at a glance**
> **Builds on:** W4 directly — the SVD is built from the eigendecomposition of `AᵀA`; this is where the whole Part I arc converges.
> **New ideas:** SVD · low-rank approximation (Eckart–Young) · PCA from two derivations.
> **In AI:** model compression, LoRA's low-rank updates, and the default tool for visualizing embedding spaces.
> **Heads-up:** Day 5.3 uses a Lagrange-multiplier recipe that isn't fully justified until Week 8 — follow MML §10.2's steps and note the IOU; you'll pay it off properly later.

### Day 5.1 — SVD: statement and geometry
**Resource:** MML §4.5 (Singular Value Decomposition); Strang Lec 29
**Do:** Compute the SVD of `A = [[3,0],[4,5]]` by hand-ish: form `AᵀA`, get its eigen-pairs → V and σ's, then `uᵢ = Avᵢ/σᵢ`. Internalize the geometry: every linear map = rotate (Vᵀ) → scale (Σ) → rotate (U).
**Quiz:**
1. For A of shape m×n, give the shapes of U, Σ, V in the full SVD.
2. How do singular values relate to eigenvalues of `AᵀA`?
3. Name two ways SVD is more general than eigendecomposition.
4. How does rank show up in Σ?

<details><summary>Answer key</summary>

1. U: m×m (orthogonal), Σ: m×n (diagonal, σ₁ ≥ σ₂ ≥ … ≥ 0), V: n×n (orthogonal).
2. `σᵢ = √λᵢ(AᵀA)`.
3. Exists for **every** matrix (rectangular, defective, anything); U and V are always orthogonal (eigendecomposition's P generally isn't).
4. rank = number of nonzero singular values.
</details>

**Review (10 min):** D4.5 (1-day) · D4.3 (3-day) · D4.1 (1-week) · D1.1 (1-month)

### Day 5.2 — Low-rank approximation, Eckart–Young
**Resource:** MML §4.6 (Matrix Approximation)
**Do:** Write A as a sum of rank-1 pieces `Σᵢ σᵢ uᵢvᵢᵀ`. In NumPy: load any grayscale image, truncate its SVD at k = 5, 20, 50, and display; plot reconstruction error vs k against the singular-value tail.
**Quiz:**
1. State Eckart–Young informally.
2. What is `‖A − A_k‖₂` exactly?
3. Storage of rank-k approx of an m×n matrix vs the full matrix?
4. Name two ML applications of low-rank structure.

<details><summary>Answer key</summary>

1. The truncated SVD `A_k = Σᵢ≤k σᵢuᵢvᵢᵀ` is the best rank-k approximation in both spectral and Frobenius norm.
2. `σ_{k+1}` — the first discarded singular value.
3. k(m + n + 1) numbers vs mn.
4. E.g., LoRA fine-tuning, recommender systems / matrix completion, model compression, PCA itself.
</details>

**Review (10 min):** D5.1 (1-day) · D4.4 (3-day) · D4.2 (1-week) · D1.2 (1-month)

### Day 5.3 — PCA I: maximum-variance derivation
**Resource:** MML §10.1–10.2 (Problem Setting; Maximum Variance Perspective)
**Do:** The stage's first real derivation-to-own: maximize `wᵀSw` subject to `‖w‖ = 1` (S = data covariance). Set up the Lagrangian, differentiate, get `Sw = λw`. Conclude: first PC = top eigenvector, projected variance = λ₁. Write it out by hand without the book, twice. *(New tool used early: the "Lagrangian" recipe gets its real justification in Week 8, Day 8.4 — today, follow MML §10.2's steps mechanically and treat the why as an IOU.)*
**Quiz:**
1. Why does PCA need the constraint `‖w‖ = 1`?
2. Write the Lagrangian for the first PC and the stationarity condition.
3. What is the variance captured by the i-th PC?
4. Why must the data be centered first?

<details><summary>Answer key</summary>

1. Without it, `wᵀSw` is unbounded — scale w up forever. We want a *direction*.
2. `L = wᵀSw − λ(wᵀw − 1)`; `∂L/∂w = 2Sw − 2λw = 0` → `Sw = λw`.
3. λᵢ, the i-th largest eigenvalue of S (fraction = λᵢ/Σⱼλⱼ).
4. Covariance is about spread around the mean; uncentered data makes the first "PC" point at the mean, not along the spread.
</details>

**Review (10 min):** D5.2 (1-day) · D4.5 (3-day) · D4.3 (1-week) · D1.3 (1-month)

### Day 5.4 — PCA II: projection view and the SVD connection
**Resource:** MML §10.3 (Projection Perspective), §10.4
**Do:** Skim the projection-error derivation; verify the punchline: minimizing reconstruction error = maximizing kept variance (the discarded error = sum of discarded eigenvalues). Then connect to SVD: for centered data matrix X (rows = samples), principal directions = right singular vectors V, and λᵢ = σᵢ²/(n−1). Confirm both routes give the same answer on a tiny 4×2 dataset.
**Quiz:**
1. Centered data X (n×d), SVD `X = UΣVᵀ`: where are the principal directions and the per-PC variances?
2. Why compute PCA via SVD of X rather than eigendecomposition of `XᵀX`?
3. What is the total reconstruction error when keeping k of d components?
4. The "scores" (projected coordinates) are which matrix product?

<details><summary>Answer key</summary>

1. Directions: columns of V; variances: `λᵢ = σᵢ²/(n−1)`.
2. Forming `XᵀX` squares the condition number; SVD on X directly is numerically safer.
3. Sum of discarded eigenvalues `Σ_{i>k} λᵢ`.
4. `XV = UΣ` (first k columns).
</details>

**Review (10 min):** D5.3 (1-day) · D5.1 (3-day) · D4.4 (1-week) · D1.4 (1-month)

### Day 5.5 — Lab + Checkpoint 5
**Do (lab):** `labs/w05_pca.py` — PCA from scratch on `sklearn.datasets.load_digits()`:
1. Center; SVD; project to 2D; scatter-plot colored by digit label.
2. Reconstruct at k = 2, 10, 30; show images; plot error vs k and overlay `Σ_{i>k} λᵢ` — they should match.
3. Sanity-check your variances against `sklearn.decomposition.PCA.explained_variance_`.

**Checkpoint quiz 5 (covers W4–W5):**
1. Singular values of `A = [[3,0],[0,−2]]`?
2. Why are all singular values ≥ 0 even when eigenvalues aren't?
3. State Eckart–Young and the value of the optimal error in spectral norm.
4. Derive `Sw = λw` from the PCA Lagrangian (3 lines).
5. Eigenvalues of S are (4, 2, 0.5, 0.5): variance fraction captured by 2 PCs?
6. Relationship between right singular vectors of centered X and eigenvectors of its covariance?
7. PD test: list the three equivalent criteria you know.
8. True/false: for symmetric PSD matrices, eigenvalues = singular values.
9. Why does PCA via `XᵀX` lose precision?
10. You compress a 1000×1000 weight matrix to rank 20. Parameter count before/after?

<details><summary>Checkpoint 5 answer key</summary>

1. 3 and 2 (singular values are magnitudes).
2. They're square roots of eigenvalues of the PSD matrix AᵀA.
3. Truncated SVD is the best rank-k approx; `‖A − A_k‖₂ = σ_{k+1}`.
4. `L = wᵀSw − λ(wᵀw−1)`; `∇_w L = 2Sw − 2λw = 0`; hence `Sw = λw`, pick top eigenvector.
5. (4+2)/7 = 6/7 ≈ 85.7%.
6. They're the same vectors (covariance = `XᵀX/(n−1)`).
7. All eigenvalues > 0; all pivots > 0; `xᵀAx > 0` for all x ≠ 0 (also: Cholesky exists).
8. True (with eigenvalues ≥ 0, A = QΛQᵀ is already an SVD).
9. cond(XᵀX) = cond(X)² — squaring the condition number.
10. 1,000,000 → 20·(1000+1000) = 40,000 (≈ 4%).
</details>

**Review (10 min):** D5.4 (1-day) · D5.2 (3-day) · D4.5 (1-week) · D1.5 (1-month)

---

# PART II · MULTIVARIABLE CALCULUS (Weeks 6–8)

How learning happens: gradients tell every parameter which way to move. Arc: gradients → chain rule/backprop → why optimization is fast or slow.

# Week 6 — Gradients, Jacobians, and gradient checking

**Milestone:** You can differentiate any scalar-valued expression involving vectors/matrices, with correct shapes, and verify it numerically.

> **📍 Week 6 at a glance**
> **Builds on:** your single-variable calculus (the Week 0 self-check) + W1 vectors. Subject change — fresh start, no linear-algebra fluency gaps can hurt you here except shapes.
> **New ideas:** partial derivative · gradient · Jacobian · derivatives with respect to matrices.
> **In AI:** training *is* gradients; the four identities of Day 6.4 appear in every derivation you'll ever write.
> **Feeling lost?** Day 6.1 is deliberately a single-variable warm-up — if even that creaks, insert one 3B1B Essence-of-Calculus day before continuing. No penalty.

### Day 6.1 — Univariate review through an ML lens
**Resource:** MML §5.1 (Differentiation of Univariate Functions)
**Do:** Derive σ′(x) = σ(x)(1 − σ(x)) for the sigmoid σ(x) = 1/(1+e⁻ˣ). Derive d/dx softplus(x) = σ(x). Write the second-order Taylor expansion of f around a and use it to explain why gradient descent uses a *local* linear model.
**Quiz:**
1. Show σ′ = σ(1 − σ) (sketch the algebra).
2. Why does σ′(x) ≤ 1/4 matter for deep sigmoid networks (one sentence)?
3. Write the 2nd-order Taylor expansion of f at a.
4. `d/dx log(1 + eˣ)` = ?

<details><summary>Answer key</summary>

1. σ′ = e⁻ˣ/(1+e⁻ˣ)² = [1/(1+e⁻ˣ)]·[e⁻ˣ/(1+e⁻ˣ)] = σ·(1−σ).
2. Each layer multiplies gradients by ≤ 1/4 → vanishing gradients in deep sigmoid nets.
3. `f(a) + f′(a)(x−a) + ½f″(a)(x−a)²`.
4. `eˣ/(1+eˣ) = σ(x)`.
</details>

**Review (10 min):** D5.5 (1-day) · D5.3 (3-day) · D5.1 (1-week) · D2.1 (1-month)

### Day 6.2 — Partial derivatives and the gradient
**Resource:** MML §5.2 (Partial Differentiation and Gradients)
**Do:** Compute gradients of: `f = x²y + y³`; `f = ‖x‖²`; `f = e^{−‖x‖²/2}`. Prove that the directional derivative `D_u f = ∇f · u` is maximized over unit u when u points along ∇f. Sketch level sets of `f(x,y) = x² + 4y²` and draw ∇f at a few points — perpendicular to level curves.
**Quiz:**
1. ∇f for `f = x²y + y³`?
2. Why does the gradient point in the steepest-ascent direction?
3. ∇f for `f(x) = ‖x‖²` (x ∈ ℝⁿ)?
4. Geometric relation between ∇f and the level set through a point?

<details><summary>Answer key</summary>

1. `(2xy, x² + 3y²)`.
2. `D_u f = ∇f·u = ‖∇f‖cos θ` for unit u — maximized at θ = 0, i.e., u ∥ ∇f.
3. `2x`.
4. Perpendicular (no change along the level set, so the full-change direction is normal to it).
</details>

**Review (10 min):** D6.1 (1-day) · D5.4 (3-day) · D5.2 (1-week) · D2.2 (1-month)

### Day 6.3 — Jacobians: vector-valued functions
**Resource:** MML §5.3 (Gradients of Vector-Valued Functions)
**Do:** Compute Jacobians of: `f(x) = Ax`; `f(x,y) = (x²y, x+y, sin x)`; elementwise `σ(x)`. Note the shape convention MML uses (numerator layout: J is m×n for f: ℝⁿ→ℝᵐ) and stick with it for the whole program.
**Quiz:**
1. Shape of the Jacobian of f: ℝⁿ → ℝᵐ?
2. Jacobian of `f(x) = Ax`?
3. Jacobian of elementwise σ applied to x ∈ ℝⁿ — what structure?
4. For compositions, how do Jacobians combine, in what order, and why do the shapes work?

<details><summary>Answer key</summary>

1. m×n (row i = gradient of fᵢ).
2. `A` itself.
3. Diagonal: `diag(σ′(x₁), …, σ′(xₙ))`.
4. `J_{f∘g}(x) = J_f(g(x)) · J_g(x)` — chain rule; (m×k)(k×n) = m×n.
</details>

**Review (10 min):** D6.2 (1-day) · D5.5 (3-day) · D5.3 (1-week) · D2.3 (1-month)

### Day 6.4 — Gradients with matrices; the identities you'll use forever
**Resource:** MML §5.4–5.5 (Gradients of Matrices; Useful Identities)
**Do:** Derive by elementwise computation, then memorize: `∇_x(aᵀx) = a`; `∇_x(xᵀAx) = (A + Aᵀ)x`; `∇_x ‖Ax − b‖² = 2Aᵀ(Ax − b)`; `∇_W ‖Wx − y‖² = 2(Wx − y)xᵀ`. Check every one by shapes: gradient of a scalar w.r.t. X has the same shape as X.
**Quiz:**
1. `∇_x (aᵀx)`?
2. `∇_x (xᵀAx)`? And when A is symmetric?
3. `∇_x ‖Ax − b‖²`?
4. `∇_W ‖Wx − y‖²` — derive the shape first, then the formula.

<details><summary>Answer key</summary>

1. `a`.
2. `(A + Aᵀ)x`; symmetric case: `2Ax`.
3. `2Aᵀ(Ax − b)`.
4. Same shape as W (m×n). Residual `r = Wx − y` (m×1), input xᵀ (1×n): `2rxᵀ` — an outer product.
</details>

**Review (10 min):** D6.3 (1-day) · D6.1 (3-day) · D5.4 (1-week) · D2.4 (1-month)

### Day 6.5 — Lab + Checkpoint 6
**Do (lab):** `labs/w06_gradcheck.py`:
1. Implement `numgrad(f, x, eps=1e-5)` with **central** differences.
2. Verify all four Day 6.4 identities numerically (relative error < 1e-6).
3. Break it on purpose: use forward differences with eps = 1e-1 and watch precision degrade — note why central differences (O(eps²) error) win.

**Checkpoint quiz 6:**
1. Derive σ′ in terms of σ.
2. ∇f and the Hessian shape for f: ℝⁿ → ℝ?
3. Compute ∇f at (1,2) for `f = x²y + y³`.
4. Jacobian of `f(x) = x ⊙ x` (elementwise square)?
5. `∇_x (xᵀAx)` for non-symmetric A — and why does the naive `2Ax` fail?
6. `∇_x ‖Ax−b‖²` — derive via chain rule in two steps.
7. Directional derivative of f at x along unit u, in terms of ∇f?
8. Why central differences over forward differences?
9. What's the shape rule for ∇ of a scalar w.r.t. a matrix?
10. Level sets of `xᵀAx` for PD A are what shapes, oriented how?

<details><summary>Checkpoint 6 answer key</summary>

1. As Day 6.1: σ′ = σ(1−σ).
2. ∇f: n-vector; Hessian: n×n (symmetric if f is C²).
3. `(2xy, x²+3y²)` at (1,2) = `(4, 13)`.
4. `diag(2x₁, …, 2xₙ)`.
5. `(A+Aᵀ)x`; xᵀAx mixes both "x slots," and differentiating each slot gives Ax and Aᵀx.
6. Outer: `g(r) = ‖r‖²`, ∇_r g = 2r; inner: r = Ax − b, Jacobian A; chain: `Aᵀ·2r = 2Aᵀ(Ax−b)`.
7. `∇f(x)·u`.
8. Error O(eps²) vs O(eps); subtraction cancels the even-order terms.
9. Same shape as the matrix.
10. Ellipsoids; axes along eigenvectors of A, with radius ∝ 1/√λᵢ.
</details>

**Review (10 min):** D6.4 (1-day) · D6.2 (3-day) · D5.5 (1-week) · D2.5 (1-month)

---

# Week 7 — Chain rule, matrix calculus, and backprop

**Milestone:** You can mechanically backpropagate through any small computation graph and derive the softmax–cross-entropy gradient.

> **📍 Week 7 at a glance**
> **Builds on:** W6 everywhere — the chain rule is just Jacobians multiplying, and shapes must keep working out.
> **New ideas:** multivariable chain rule · Hessian · computation graphs · backpropagation · `p − y`.
> **In AI:** this week *is* deep learning's engine room; the Stage 1 gate is built directly on it.
> **Feeling lost?** Read the CS231n backprop notes before MML §5.6 — the graph pictures make the formulas inevitable.

### Day 7.1 — The multivariable chain rule
**Resource:** MML §5.2.2; P&H sections 1–4 (intro through "Derivatives of vector element-wise binary operators")
**Do:** For `f(x, y)` with `x = x(t)`, `y = y(t)`, compute `df/dt` two ways (substitute-then-differentiate vs chain rule) on `f = x²y`, `x = sin t`, `y = t²`. Then a 2-layer scalar chain: `z = w₂·tanh(w₁·x)` — compute `∂z/∂w₁`.
**Quiz:**
1. State the chain rule for `f(x(t), y(t))`.
2. Compute `df/dt` for `f = x²y`, `x = sin t`, `y = t²` (leave in terms of t).
3. For `z = w₂·tanh(w₁x)`: `∂z/∂w₁`?
4. In Jacobian language, what is the chain rule for `f(g(h(x)))`?

<details><summary>Answer key</summary>

1. `df/dt = (∂f/∂x)(dx/dt) + (∂f/∂y)(dy/dt)` — sum over paths.
2. `2xy·cos t + x²·2t = 2 sin t · t² · cos t + 2t·sin²t`.
3. `w₂ · (1 − tanh²(w₁x)) · x`.
4. `J_f · J_g · J_h`, evaluated at the right intermediate points, multiplied right-to-left from input.
</details>

**Review (10 min):** D6.5 (1-day) · D6.3 (3-day) · D6.1 (1-week) · D3.1 (1-month)

### Day 7.2 — Matrix calculus practice (the ML workhorse derivatives)
**Resource:** P&H, remaining sections (through "The gradient of neuron activation"); cross-check with MML §5.5
**Do:** Work P&H's running example: `∂/∂w [ σ(wᵀx + b) ]` step by step. Then the single most important derivative in deep learning — derive it today, you'll use it for years: for softmax `p = softmax(z)` and cross-entropy `L = −Σ yᵢ log pᵢ` (one-hot y): **`∂L/∂z = p − y`**.
**Quiz:**
1. `∂L/∂z` for softmax + cross-entropy?
2. Sketch why: what are `∂L/∂pᵢ` and the softmax Jacobian `∂pᵢ/∂zⱼ`?
3. `∂/∂b σ(wᵀx + b)`?
4. Why is `p − y` numerically nicer than multiplying the two Jacobians explicitly?

<details><summary>Answer key</summary>

1. `p − y`.
2. `∂L/∂pᵢ = −yᵢ/pᵢ`; softmax Jacobian `∂pᵢ/∂zⱼ = pᵢ(δᵢⱼ − pⱼ)`; contracting them collapses to `p − y`.
3. `σ′(wᵀx + b) = σ(1−σ)` evaluated there.
4. No huge/unstable intermediate Jacobian; no division by small pᵢ — the singularities cancel analytically.
</details>

**Review (10 min):** D7.1 (1-day) · D6.4 (3-day) · D6.2 (1-week) · D3.2 (1-month)

### Day 7.3 — Hessians and second-order structure
**Resource:** MML §5.7 (Higher-Order Derivatives), §5.8 (Multivariate Taylor)
**Do:** Compute Hessians of `f = x² + xy + y²` and `f = x² − y²`; classify the critical points. Write the multivariate 2nd-order Taylor expansion and connect: convex ⟺ Hessian PSD everywhere. Relate to Week 4: the Hessian's eigenvalues are the curvatures along its eigenvectors.
**Quiz:**
1. Hessian of `f = x² + xy + y²`; is f convex?
2. Hessian of `f = x² − y²`; what kind of critical point is the origin?
3. Multivariate 2nd-order Taylor of f at x₀ along step d?
4. What do the Hessian's eigenvalues/eigenvectors mean geometrically at a minimum?

<details><summary>Answer key</summary>

1. `[[2,1],[1,2]]` — eigenvalues 3, 1 > 0 → PD → strictly convex.
2. `[[2,0],[0,−2]]` — indefinite → saddle point.
3. `f(x₀) + ∇f(x₀)ᵀd + ½ dᵀH(x₀) d`.
4. Curvature: large λ = steep direction, small λ = flat direction; eigenvectors are the principal curvature axes (this is why ill-conditioned Hessians slow gradient descent).
</details>

**Review (10 min):** D7.2 (1-day) · D6.5 (3-day) · D6.3 (1-week) · D3.3 (1-month)

### Day 7.4 — Backpropagation and computation graphs
**Resource:** MML §5.6 (Backpropagation and Automatic Differentiation); CS231n backprop notes
**Do:** Draw the computation graph for `L = (σ(wx + b) − y)²` and backpropagate by hand, filling in every local gradient on the graph (CS231n style). Rules: gradients **multiply along a path** and **add across paths**. Then do one graph with a fan-out (a variable used twice, e.g., `f = x·σ(x)`) to force the add-across-paths rule.
**Quiz:**
1. The two rules of backprop on a graph?
2. For `L = (σ(wx+b) − y)²` with x=1, w=0, b=0, y=1: compute L and ∂L/∂w.
3. For `f = x·σ(x)`: `f′(x)`?
4. Forward-mode vs reverse-mode autodiff: which does deep learning use and why?

<details><summary>Answer key</summary>

1. Multiply local gradients along a path; sum contributions across parallel paths.
2. σ(0) = 0.5 → L = 0.25. `∂L/∂w = 2(σ−y)·σ(1−σ)·x = 2(−0.5)(0.25)(1) = −0.25`.
3. `σ(x) + x·σ(x)(1−σ(x))` (two paths: direct and through σ).
4. Reverse mode: one backward pass gets the gradient of ONE scalar (the loss) w.r.t. ALL parameters — cost ≈ one forward pass, vs n forward-mode passes.
</details>

**Review (10 min):** D7.3 (1-day) · D7.1 (3-day) · D6.4 (1-week) · D3.4 (1-month)

### Day 7.5 — Lab + Checkpoint 7
**Do (lab):** `labs/w07_autograd.py` — a ~80-line scalar autograd engine (micrograd-style):
1. A `Value` class storing `data`, `grad`, `_backward`; support `+`, `*`, `tanh`, `**`.
2. Topological sort + `backward()`.
3. Verify against your Week 6 numerical gradient checker on 3 expressions, including one with fan-out.

**Checkpoint quiz 7:**
1. Chain rule for `f(g(x))` with f: ℝᵐ→ℝ, g: ℝⁿ→ℝᵐ — gradient of the composite?
2. Derive `∂L/∂z = p − y` (outline the 3 steps).
3. Hessian of `f(x) = ½xᵀQx − bᵀx` (Q symmetric)? Where is the unique minimum if Q is PD?
4. Classify the origin for `f = 3x² + 4xy + y²`.
5. `d/dx tanh(x)` in terms of tanh?
6. Backprop `f = (x + y)·z` at x=2, y=3, z=4: all three partials.
7. Why do gradients add when a variable fans out?
8. One backward pass computes what, at what cost relative to forward?
9. `f = x·σ(x)` (SiLU/swish): derivative at x = 0?
10. Your analytic gradient disagrees with numerical at relative error 1e-2. Name two likely causes.

<details><summary>Checkpoint 7 answer key</summary>

1. `∇(f∘g)(x) = J_g(x)ᵀ ∇f(g(x))` (n-vector).
2. `∂L/∂pᵢ = −yᵢ/pᵢ`; softmax Jacobian `pᵢ(δᵢⱼ − pⱼ)`; contract and use Σyᵢ = 1 → `p − y`.
3. H = Q; minimum at `x* = Q⁻¹b` (set ∇ = Qx − b = 0).
4. H = `[[6,4],[4,2]]`, det = −4 < 0 → indefinite → saddle.
5. `1 − tanh²x`.
6. `∂f/∂z = x+y = 5`; `∂f/∂x = ∂f/∂y = z = 4`.
7. Total derivative sums the contributions of each use (each path) — linearity of differentiation.
8. ∇ of one scalar output w.r.t. **all** inputs/parameters; ~same order of cost as one forward pass.
9. `σ(0) + 0·σ′(0) = 0.5`.
10. Bug in analytic formula (wrong transpose/shape, missing term, fan-out not summed); or numerical issue (eps too big/small, non-smooth point, forward instead of central differences).
</details>

**Review (10 min):** D7.4 (1-day) · D7.2 (3-day) · D6.5 (1-week) · D3.5 (1-month)

---

# Week 8 — Optimization: gradient descent, conditioning, constraints

**Milestone:** You understand *why* GD converges or crawls (condition number), what momentum buys, and how Lagrange multipliers handle constraints.

> **📍 Week 8 at a glance**
> **Builds on:** W7 gradients (the algorithm) + W4 eigenvalues (the *speed limit*: curvature = Hessian eigenvalues).
> **New ideas:** convexity · gradient-descent convergence analysis · condition number · momentum · Lagrange multipliers.
> **In AI:** why learning rates blow up, why Adam exists, and the constrained-optimization tool behind PCA, SVMs, and RLHF's KL penalty.
> **Payoff:** Day 8.4 retroactively justifies the Week 5 PCA derivation — the IOU gets paid here.

### Day 8.1 — Critical points and convexity
**Resource:** MML §7.3 (Convex Optimization — the definitional part); §7.1 intro
**Do:** Prove: for convex f, any local minimum is global (2-line contradiction via the chord definition). Verify convexity of `f(x) = ‖Ax − b‖²` via the Hessian (`2AᵀA` — Week 4 says PSD!). Find and classify all critical points of `f = x³ − 3x` and `f = x⁴`.
**Quiz:**
1. Two equivalent definitions of convexity for differentiable f?
2. Why is `‖Ax − b‖²` always convex?
3. For convex f, what's special about critical points?
4. Is `f = x⁴` strictly convex? Is its minimizer unique? What about f″ at the min?

<details><summary>Answer key</summary>

1. Chord above graph: `f(λx + (1−λ)y) ≤ λf(x) + (1−λ)f(y)`; first-order: `f(y) ≥ f(x) + ∇f(x)ᵀ(y−x)`; (second-order: H ⪰ 0).
2. Hessian = `2AᵀA` ⪰ 0 (PSD for any A).
3. ∇f = 0 ⟹ global minimum.
4. Yes strictly convex; unique min at 0; but f″(0) = 0 — strict convexity doesn't require PD Hessian everywhere.
</details>

**Review (10 min):** D7.5 (1-day) · D7.3 (3-day) · D7.1 (1-week) · D4.1 (1-month)

### Day 8.2 — Gradient descent on quadratics (do the math, not vibes)
**Resource:** MML §7.1 (Optimization Using Gradient Descent)
**Do:** The classic analysis, by hand: for `f = ½xᵀQx` (Q symmetric PD), GD is `x_{k+1} = (I − ηQ)x_k`. Diagonalize: each eigen-component contracts by `|1 − ηλᵢ|`. Derive: convergence iff `η < 2/λ_max`; optimal fixed step `η* = 2/(λ_min + λ_max)`; rate `(κ−1)/(κ+1)` where `κ = λ_max/λ_min`.
**Quiz:**
1. Write one GD step for `f = ½xᵀQx` and the closed form for x_k.
2. Exact condition on η for convergence?
3. Define the condition number κ and state the optimal-step contraction rate.
4. Q has eigenvalues 1 and 100. Roughly how many iterations to halve the error in the slow direction with η = 1/100... wait, with optimal η? (Estimate, don't compute exactly.)

<details><summary>Answer key</summary>

1. `x_{k+1} = x_k − ηQx_k = (I − ηQ)x_k`; so `x_k = (I − ηQ)^k x_0`.
2. `0 < η < 2/λ_max` (so that `|1 − ηλᵢ| < 1` for all i).
3. `κ = λ_max/λ_min`; best rate per step = `(κ−1)/(κ+1)`.
4. κ = 100 → rate ≈ 99/101 ≈ 0.980; need k with 0.980^k = 0.5 → k ≈ ln 2 / 0.0198 ≈ **35 iterations** per halving. (Conditioning hurts.)
</details>

**Review (10 min):** D8.1 (1-day) · D7.4 (3-day) · D7.2 (1-week) · D4.2 (1-month)

### Day 8.3 — Condition number and momentum
**Resource:** Goh, "Why Momentum Really Works" (distill.pub/2017/momentum) — read interactively
**Do:** On `f = ½(x² + 100y²)`: run GD mentally/on paper from (10, 1) and explain the zig-zag (step limited by the steep direction, crawl in the flat one). Read the momentum analysis; record the punchline: momentum improves the rate from `(κ−1)/(κ+1)` to `(√κ−1)/(√κ+1)`.
**Quiz:**
1. Why does GD zig-zag on ill-conditioned quadratics?
2. Write the heavy-ball/momentum update.
3. What's the momentum speedup in terms of κ?
4. κ = 10⁴: compare per-step rates for GD vs momentum (roughly).

<details><summary>Answer key</summary>

1. η must respect the steepest curvature (λ_max), making steps in the flat direction tiny; the steep direction overshoots back and forth while the flat one inches along.
2. `v_{k+1} = βv_k − η∇f(x_k)`; `x_{k+1} = x_k + v_{k+1}` (sign conventions vary).
3. Effective κ becomes √κ: rate `(√κ−1)/(√κ+1)`.
4. GD: ≈ 1 − 2/κ = 0.9998 (10⁴-ish steps per error-halving); momentum: ≈ 1 − 2/√κ = 0.98 (~35 steps). ~100× fewer iterations.
</details>

**Review (10 min):** D8.2 (1-day) · D7.5 (3-day) · D7.3 (1-week) · D4.3 (1-month)

### Day 8.4 — Constrained optimization: Lagrange multipliers
**Resource:** MML §7.2 (Constrained Optimization and Lagrange Multipliers)
**Do:** Solve by Lagrangian: (a) min `x + y` s.t. `x² + y² = 1`; (b) max `xᵀAx` s.t. `‖x‖ = 1` — recognize this as Day 5.3's PCA derivation, now fully justified. Geometric picture: at the optimum, ∇f ∥ ∇g (the constraint surface's normal).
**Quiz:**
1. Why must ∇f ∥ ∇g at a constrained optimum (one sentence, geometric)?
2. Solve min `x + y` s.t. `x² + y² = 1`.
3. The multiplier λ for "max xᵀAx s.t. ‖x‖² = 1" turns out to equal what?
4. Write the Lagrangian and stationarity conditions for min f(x) s.t. g(x) = 0.

<details><summary>Answer key</summary>

1. If ∇f had a component tangent to the constraint surface, you could slide along the surface and improve f.
2. `L = x + y − λ(x²+y²−1)`: 1 = 2λx, 1 = 2λy → x = y = ±√2/2; min value −√2 at `(−√2/2, −√2/2)`.
3. The eigenvalue — at the optimum, `Ax = λx` and `xᵀAx = λ`. (λ_max for the max problem.)
4. `L(x, λ) = f(x) − λg(x)`; `∇_x L = 0` and `g(x) = 0`.
</details>

**Review (10 min):** D8.3 (1-day) · D8.1 (3-day) · D7.4 (1-week) · D4.4 (1-month)

### Day 8.5 — Lab + Checkpoint 8
**Do (lab):** `labs/w08_gd.py`:
1. Implement GD and GD+momentum as functions taking `(f, grad, x0, eta, steps)`.
2. Run both on `f = ½(x² + 100y²)` from (10, 1); plot trajectories on contour lines (this is THE plot of the week).
3. Run on the Rosenbrock function; observe a non-convex valley. Log: steps to reach `f < 1e-3` for 3 learning rates each.

**Checkpoint quiz 8:**
1. Give the first-order convexity characterization.
2. Why is the sum of convex functions convex? (One line.)
3. Critical points of `f = x³ − 3x` and their types?
4. GD on `½xᵀQx`: derive the per-eigendirection contraction factor.
5. Condition for divergence of GD on that quadratic?
6. κ = 400: per-halving iteration estimates with and without momentum?
7. Solve max `xy` s.t. `x + y = 10` via Lagrangian.
8. Why does PCA's Lagrangian solution land on an eigenvector?
9. Logistic regression's loss is convex. What does that buy you practically?
10. Name the quantity that controls GD speed on quadratics, and the two Week-4 objects it's built from.

<details><summary>Checkpoint 8 answer key</summary>

1. `f(y) ≥ f(x) + ∇f(x)ᵀ(y − x)` for all x, y — the graph sits above every tangent plane.
2. Chord inequality (or PSD Hessians) add.
3. f′ = 3x² − 3 = 0 → x = ±1; f″ = 6x → x = 1 local min, x = −1 local max.
4. Write x in Q's eigenbasis; component i maps to `(1 − ηλᵢ)`× itself per step.
5. `η ≥ 2/λ_max` (some `|1 − ηλᵢ| ≥ 1`).
6. GD rate ≈ 1 − 2/400 → ~139 steps per halving; momentum ≈ 1 − 2/20 → ~7 steps. (ln2/(2/κ), ln2/(2/√κ).)
7. `L = xy − λ(x+y−10)`: y = λ, x = λ → x = y = 5, max 25.
8. Stationarity gives `Sw = λw` — exactly the eigenvector equation.
9. Any local min found by GD is the global min; no bad local minima.
10. Condition number κ = λ_max/λ_min — eigenvalues of the Hessian (Q).
</details>

**Review (10 min):** D8.4 (1-day) · D8.2 (3-day) · D7.5 (1-week) · D4.5 (1-month)

---

# PART III · PROBABILITY (Weeks 9–12)

The language of uncertainty — and of every loss function. Arc: events & conditioning → random variables & expectations → joint structure & Gaussians → limit theorems & MLE, landing at the gate.

# Week 9 — Probability foundations

**Milestone:** You can compute with conditional probability and Bayes' rule fluently and define discrete random variables precisely.

> **📍 Week 9 at a glance**
> **Builds on:** counting and fractions. Genuinely from zero — another fresh start; Parts I–II are not prerequisites this week.
> **New ideas:** probability axioms · conditional probability · Bayes' rule · independence · random variables · Binomial.
> **In AI:** Bayes' rule is the spine of all inference; "random variable as a *function*" is the precision that prevents every later confusion.
> **Feeling lost?** The Stat 110 lectures are warmer than the book — watch first, read second.

### Day 9.1 — Sample spaces, axioms, counting
**Resource:** BH §1.1–1.4, 1.6; Stat 110 Lecture 1
**Do:** Solve the birthday problem from scratch (P(no shared birthday among k people)); find the smallest k with P(match) > 0.5. Do 3 counting problems from BH Ch 1 exercises (sampling with/without replacement, ordered/unordered table).
**Quiz:**
1. State the two probability axioms (non-negativity aside) that everything else follows from.
2. P(at least one shared birthday) for k people — write the formula.
3. How many ways to choose an unordered committee of 4 from 10 people?
4. Why does the "naive" definition P = favorable/total require equally likely outcomes? Give a failure example.

<details><summary>Answer key</summary>

1. P(S) = 1 (whole space); countable additivity: P(∪ disjoint Aᵢ) = Σ P(Aᵢ).
2. `1 − (365·364···(365−k+1))/365^k`; k = 23 gives > 0.5.
3. C(10,4) = 210.
4. Outcomes must be symmetric; e.g., "lottery: win or lose" is two outcomes but not 50/50.
</details>

**Review (10 min):** D8.5 (1-day) · D8.3 (3-day) · D8.1 (1-week) · D5.1 (1-month)

### Day 9.2 — Conditional probability and Bayes' rule
**Resource:** BH §2.1–2.4; Stat 110 Lecture 4
**Do:** Derive Bayes' rule from the definition of conditional probability (2 lines). Then the canonical medical-test problem: prevalence 1%, sensitivity 95%, specificity 90% — compute P(disease | positive) exactly. Draw the 10,000-person frequency table; note how the false positives from the healthy 99% swamp the true positives.
**Quiz:**
1. Define P(A|B) and derive Bayes' rule.
2. Compute P(disease | positive) for the numbers above.
3. What is the law of total probability (LOTP)?
4. "P(A|B) = P(B|A)" — name the fallacy and give a one-line counterexample.

<details><summary>Answer key</summary>

1. `P(A|B) = P(A∩B)/P(B)`; then `P(A|B) = P(B|A)P(A)/P(B)`.
2. `(0.01·0.95) / (0.01·0.95 + 0.99·0.10) = 0.0095/0.1085 ≈ 0.0876` ≈ **8.8%**.
3. `P(B) = Σᵢ P(B|Aᵢ)P(Aᵢ)` over a partition {Aᵢ}.
4. Prosecutor's fallacy / confusion of the inverse. P(speaks English | American) ≫ P(American | speaks English).
</details>

**Review (10 min):** D9.1 (1-day) · D8.4 (3-day) · D8.2 (1-week) · D5.2 (1-month)

### Day 9.3 — Independence, LOTP, classic puzzles
**Resource:** BH §2.5–2.8
**Do:** Monty Hall: solve by explicit conditioning (LOTP over where the car is), not intuition. Show pairwise independence ≠ mutual independence with the classic two-coins XOR example. Solve one "conditioning is the soul of statistics" BH exercise.
**Quiz:**
1. Define independence of A and B; how does it generalize to three events?
2. Monty Hall: P(win | switch)?
3. X, Y fair coins, Z = XOR. Show pairwise but not mutual independence.
4. A and B disjoint with positive probabilities — independent?

<details><summary>Answer key</summary>

1. `P(A∩B) = P(A)P(B)`; mutual independence also needs `P(A∩B∩C) = P(A)P(B)P(C)` plus all pairs.
2. 2/3.
3. Each pair is independent (check the four combos: each pair uniform), but P(X=1,Y=1,Z=1)... Z is determined by X,Y: P(all three) ≠ product (e.g., X=1, Y=1 forces Z=0).
4. No — disjointness is extreme *dependence*: knowing A occurred makes B impossible.
</details>

**Review (10 min):** D9.2 (1-day) · D8.5 (3-day) · D8.3 (1-week) · D5.3 (1-month)

### Day 9.4 — Random variables, PMFs, Bernoulli & Binomial
**Resource:** BH §3.1–3.3, 3.6 (Distributions; Bernoulli/Binomial; CDFs)
**Do:** Write the precise definition: an r.v. is a *function* from the sample space to ℝ. Derive the Binomial PMF from counting. Verify the Bin(3, 1/2) PMF sums to 1. Plot Binomial PMFs for (n,p) = (10, 0.5), (10, 0.1) by hand or NumPy.
**Quiz:**
1. What *is* a random variable, formally?
2. Derive the Binomial(n, p) PMF.
3. X ~ Bin(5, 0.2): P(X = 0)? P(X ≥ 1)?
4. List the three properties a valid CDF must satisfy.

<details><summary>Answer key</summary>

1. A function X: S → ℝ assigning a number to each outcome; "P(X = x)" means P of the preimage.
2. Choose which k of n trials succeed: `C(n,k) p^k (1−p)^{n−k}`.
3. `0.8⁵ = 0.32768`; `1 − 0.32768 = 0.67232`.
4. Non-decreasing; right-continuous; limits 0 at −∞ and 1 at +∞.
</details>

**Review (10 min):** D9.3 (1-day) · D9.1 (3-day) · D8.4 (1-week) · D5.4 (1-month)

### Day 9.5 — Lab + Checkpoint 9
**Do (lab):** `labs/w09_montecarlo.py`:
1. Simulate the birthday problem (k = 23, 100k trials) and compare with the exact formula.
2. Simulate Monty Hall (switch vs stay, 100k trials each).
3. Simulate Bin(10, 0.3) via 10 Bernoulli draws; compare empirical PMF to the formula (bar chart overlay).

**Checkpoint quiz 9:**
1. From the axioms, prove P(Aᶜ) = 1 − P(A).
2. Birthday problem: write P(no match) for k = 23 (formula only) and its rough value.
3. Derive Bayes' rule; state LOTP.
4. Spam filter: 40% of mail is spam; "free" appears in 30% of spam, 1% of ham. P(spam | "free")?
5. Monty Hall with 100 doors (host opens 98 goats): P(win | switch)?
6. Define mutual independence for 3 events; give the standard counterexample to "pairwise ⇒ mutual."
7. Derive the Binomial PMF.
8. X ~ Bin(4, 0.5): full PMF table.
9. A CDF jumps at x = 2 from 0.3 to 0.7. What is P(X = 2)?
10. True/false: a random variable is a number that varies randomly. Correct the statement if false.

<details><summary>Checkpoint 9 answer key</summary>

1. A and Aᶜ disjoint, union = S: P(A) + P(Aᶜ) = P(S) = 1.
2. `365·364···343 / 365²³` ≈ 0.493 (so P(match) ≈ 0.507).
3. As Day 9.2.
4. `(0.4·0.3)/(0.4·0.3 + 0.6·0.01) = 0.12/0.126 ≈ 0.952`.
5. 99/100.
6. All pairs factor AND the triple factors; XOR example from Day 9.3.
7. As Day 9.4.
8. 1/16, 4/16, 6/16, 4/16, 1/16 for k = 0..4.
9. 0.4 (the jump size).
10. False — it's a *function* from outcomes to numbers; the randomness lives in the outcome.
</details>

**Review (10 min):** D9.4 (1-day) · D9.2 (3-day) · D8.5 (1-week) · D5.5 (1-month)

---

# Week 10 — Expectation, variance, continuous distributions

**Milestone:** You can compute expectations and variances fluently (including via linearity and LOTUS) and work with PDFs/CDFs of the core continuous distributions.

> **📍 Week 10 at a glance**
> **Builds on:** W9's random variables; single-variable integration shows up for continuous distributions (Week 0 self-check level is enough).
> **New ideas:** expectation & linearity · variance · LOTUS · PDFs/CDFs · Uniform, Normal, Exponential, Poisson.
> **In AI:** every loss is an expectation; every sampler traces back to Day 10.3's inverse-CDF trick.
> **Feeling lost?** Linearity-of-expectation problems (Day 10.1) are the week's one *technique* — drill extras from BH Ch 4 before moving on.

### Day 10.1 — Expectation and linearity
**Resource:** BH §4.1–4.3 (Expectation; Linearity; Geometric/Negative Binomial as practice)
**Do:** Prove linearity of expectation for discrete r.v.s. Use the **indicator trick** on two classics: expected number of fixed points of a random permutation (= 1), and the coupon collector's expected draws (n·Hₙ). Note: linearity needs NO independence — this is the single most-used proof trick in ML theory.
**Quiz:**
1. State linearity of expectation. What independence assumption does it need?
2. Expected number of fixed points of a random permutation of n items?
3. Expected number of distinct birthdays among 3 people (365 days)? Set up with indicators.
4. X ~ Geometric(p) (trials until first success): E[X]?

<details><summary>Answer key</summary>

1. `E[aX + bY] = aE[X] + bE[Y]` — none whatsoever.
2. Σ E[Iᵢ] = n·(1/n) = 1.
3. `365·(1 − (364/365)³)` ≈ 2.99 — each day contributes P(someone has it).
4. 1/p.
</details>

**Review (10 min):** D9.5 (1-day) · D9.3 (3-day) · D9.1 (1-week) · D6.1 (1-month)

### Day 10.2 — Variance, LOTUS, Poisson
**Resource:** BH §4.5–4.6 (LOTUS; Variance), §4.7 (Poisson)
**Do:** Prove `Var(X) = E[X²] − (E[X])²`. Compute Var for Bernoulli(p) and then Bin(n,p) via independence. Derive E[X] = λ for Poisson directly from the PMF. State LOTUS (`E[g(X)] = Σ g(x)pₓ(x)`) and note the trap: `E[g(X)] ≠ g(E[X])` in general.
**Quiz:**
1. Prove the variance shortcut formula.
2. Var(Bernoulli(p))? Var(Bin(n,p)) and what justifies the n× step?
3. Poisson(λ): E and Var?
4. X uniform on {−1, 0, 1}: E[X²] vs (E[X])² — compute both.

<details><summary>Answer key</summary>

1. `E[(X−μ)²] = E[X²] − 2μE[X] + μ² = E[X²] − μ²`.
2. `p(1−p)`; `np(1−p)` — variance adds across **independent** trials.
3. Both λ.
4. E[X] = 0 so (E[X])² = 0; E[X²] = 2/3. (LOTUS in action — they differ.)
</details>

**Review (10 min):** D10.1 (1-day) · D9.4 (3-day) · D9.2 (1-week) · D6.2 (1-month)

### Day 10.3 — Continuous r.v.s, Uniform, universality
**Resource:** BH §5.1–5.3 (PDFs; Uniform; Universality of the Uniform)
**Do:** Get the measure-zero point clear: for continuous X, P(X = x) = 0 and the PDF is a *density* (can exceed 1!). Derive E[X] and Var for Uniform(0,1). Work through universality: if U ~ Unif(0,1) then `F⁻¹(U)` has CDF F — this is **inverse-CDF sampling**, how samplers are built.
**Quiz:**
1. Why can a PDF take values > 1? Give an example.
2. E and Var of Uniform(0, 1)?
3. State universality of the Uniform (both directions).
4. How do you sample from Exponential(λ) given only `rand()`?

<details><summary>Answer key</summary>

1. Only the *integral* must be 1: Unif(0, 1/2) has density 2 on its support.
2. 1/2 and 1/12.
3. `F⁻¹(U) ~ F`; and if X ~ F (continuous, strictly increasing) then `F(X) ~ Unif(0,1)`.
4. Invert the CDF `F = 1 − e^{−λx}`: `X = −ln(1−U)/λ` (or −ln U/λ since 1−U ~ U).
</details>

**Review (10 min):** D10.2 (1-day) · D9.5 (3-day) · D9.3 (1-week) · D6.3 (1-month)

### Day 10.4 — Normal and Exponential; moments
**Resource:** BH §5.4–5.5 (Normal; Exponential); skim §6.1–6.4 (moments)
**Do:** Standardization: show that if X ~ N(μ, σ²) then (X−μ)/σ ~ N(0,1). Memorize 68–95–99.7. Prove the exponential's memorylessness `P(X > s+t | X > s) = P(X > t)`. Look up why the Gaussian density's normalizing constant is √(2π) (the polar-coordinates trick — follow it once).
**Quiz:**
1. X ~ N(5, 4): P(X > 7) in terms of Φ, and roughly?
2. State and prove memorylessness for Exponential(λ).
3. What makes the Gaussian "special" for sums? (One sentence — full treatment in W12.)
4. The MGF `E[e^{tX}]` — what is it for, in one sentence?

<details><summary>Answer key</summary>

1. σ = 2, so P(Z > 1) = 1 − Φ(1) ≈ 0.159.
2. `P(X > s+t | X > s) = e^{−λ(s+t)}/e^{−λs} = e^{−λt}`.
3. Sums (and means) of many independent contributions converge to it — CLT; also closed under linear combinations.
4. A transform whose derivatives at 0 generate the moments, and which converts sums of independent r.v.s into products.
</details>

**Review (10 min):** D10.3 (1-day) · D10.1 (3-day) · D9.4 (1-week) · D6.4 (1-month)

### Day 10.5 — Lab + Checkpoint 10
**Do (lab):** `labs/w10_sampling.py`:
1. Inverse-CDF sampler for Exponential(2); histogram vs analytic PDF.
2. Verify 68–95–99.7 empirically on `np.random.randn(10**6)`.
3. CLT preview: histogram of means of 50 Unif(0,1) draws (10k reps) — overlay the predicted N(0.5, 1/(12·50)).

**Checkpoint quiz 10:**
1. Linearity of expectation: statement + the assumption it does NOT need.
2. 20 people, 365 days: expected number of days that are someone's birthday?
3. Prove Var(aX + b) = a²Var(X).
4. X ~ Poisson(3): P(X = 0)? E[X²]?
5. LOTUS: compute E[X²] for X ~ Unif(0,1) — and why isn't it (1/2)²?
6. Density of Unif(0, 1/10) on its support — and why that's fine.
7. Derive the inverse-CDF sampler for Exponential(λ).
8. X ~ N(0,1): P(|X| > 2) ≈ ?
9. Memorylessness: which discrete distribution has it, and which continuous?
10. E[1/X] vs 1/E[X] for positive non-constant X — which is bigger and what inequality says so?

<details><summary>Checkpoint 10 answer key</summary>

1. E[ΣXᵢ] = ΣE[Xᵢ]; needs NO independence.
2. `365(1 − (364/365)²⁰) ≈ 19.5`.
3. `E[(aX+b − aμ−b)²] = E[a²(X−μ)²] = a²Var(X)`.
4. `e⁻³ ≈ 0.0498`; `E[X²] = Var + mean² = 3 + 9 = 12`.
5. `∫₀¹ x² dx = 1/3` ≠ 1/4 — LOTUS integrates g(x) against the density; squaring doesn't commute with averaging.
6. 10 — integrates to 1 over an interval of length 1/10.
7. `F(x) = 1 − e^{−λx} = u` → `x = −ln(1−u)/λ`.
8. ≈ 0.05 (more precisely 0.0455).
9. Geometric (discrete); Exponential (continuous) — and they're the only ones.
10. `E[1/X] ≥ 1/E[X]` — Jensen's inequality (1/x convex on x > 0).
</details>

**Review (10 min):** D10.4 (1-day) · D10.2 (3-day) · D9.5 (1-week) · D6.5 (1-month)

---

# Week 11 — Joint distributions and the multivariate Gaussian

**Milestone:** You can manipulate joint/marginal/conditional distributions and state the multivariate Gaussian's key closure properties (the engine behind GPs, Kalman filters, and diffusion models).

> **📍 Week 11 at a glance**
> **Builds on:** W10 expectations + a deliberate Part I reunion — covariance matrices are PSD (W4), their eigenvectors are ellipse axes (W4), sampling uses Cholesky (W4–5 territory).
> **New ideas:** joint/marginal/conditional · covariance & correlation · the multivariate Gaussian · Gaussian conditioning.
> **In AI:** Day 11.4's conditioning formula single-handedly runs Gaussian processes, Kalman filters, and diffusion posteriors.
> **Feeling lost?** Stare at MML §6.5's ellipse figures until "Σ's eigenvectors = the cloud's axes" feels obvious, then do the algebra.

### Day 11.1 — Joint, marginal, conditional distributions
**Resource:** BH §7.1 (Joint, Marginal, and Conditional)
**Do:** For a discrete 2D table (make one: 3×3 joint PMF), compute both marginals and a conditional PMF. For continuous: verify that marginalizing means integrating out a variable. Write the factorization `p(x,y) = p(x|y)p(y)` and chain it for 3 variables — this factorization IS how autoregressive language models define a distribution over sequences.
**Quiz:**
1. How do you get a marginal from a joint (discrete and continuous)?
2. Define p(x|y) in terms of the joint.
3. Chain-rule factorization of p(x₁, x₂, x₃)?
4. X, Y independent ⟺ what about the joint? And what shape does the support have to permit?

<details><summary>Answer key</summary>

1. Sum/integrate over the other variable: `p(x) = Σ_y p(x,y)` or `∫ p(x,y) dy`.
2. `p(x|y) = p(x,y)/p(y)` (for p(y) > 0).
3. `p(x₁)p(x₂|x₁)p(x₃|x₁,x₂)` — any ordering works.
4. Joint = product of marginals everywhere; support must be a product set (rectangle) — a triangular support already kills independence.
</details>

**Review (10 min):** D10.5 (1-day) · D10.3 (3-day) · D10.1 (1-week) · D7.1 (1-month)

### Day 11.2 — Covariance and correlation
**Resource:** BH §7.3 (Covariance and Correlation)
**Do:** Prove: `Cov(X,Y) = E[XY] − E[X]E[Y]`; `Var(X+Y) = Var X + Var Y + 2Cov(X,Y)`. Show independence ⟹ Cov = 0 but NOT conversely: take X ~ Unif{−1,0,1}, Y = X² and compute Cov = 0 despite total dependence. Assemble the covariance *matrix* Σ for a random vector and prove it's PSD (Week 4 callback).
**Quiz:**
1. Var(X + Y) for correlated X, Y?
2. Cov = 0 but dependent: give the example.
3. Prove Σ = Cov matrix is PSD.
4. Correlation is bounded in [−1, 1] — which inequality from Week 3 is this, in disguise?

<details><summary>Answer key</summary>

1. `Var X + Var Y + 2Cov(X,Y)`.
2. X ∈ {−1,0,1} uniform, Y = X²: E[XY] = E[X³] = 0 = E[X]E[Y], yet Y is a function of X.
3. `aᵀΣa = Var(aᵀX) ≥ 0` for any a.
4. Cauchy–Schwarz, applied to the inner product `⟨U,V⟩ = E[UV]` on centered r.v.s.
</details>

**Review (10 min):** D11.1 (1-day) · D10.4 (3-day) · D10.2 (1-week) · D7.2 (1-month)

### Day 11.3 — The multivariate Gaussian
**Resource:** MML §6.5 (Gaussian Distribution); BH §7.5 (Multivariate Normal)
**Do:** Unpack the density `N(x | μ, Σ) = (2π)^{−d/2}|Σ|^{−1/2} exp(−½(x−μ)ᵀΣ⁻¹(x−μ))` term by term: the quadratic form (Week 4!), the determinant as volume (Week 4!), level sets as ellipsoids with axes = eigenvectors of Σ (Week 4!). Definition worth knowing: X is MVN iff **every** linear combination aᵀX is univariate normal.
**Quiz:**
1. What geometric objects are the level sets of the MVN density, and what sets their axes/lengths?
2. Why must Σ be PD for the density to exist?
3. Σ = [[4,0],[0,1]]: describe the cloud. Σ = [[1,0.9],[0.9,1]]?
4. For MVN (and essentially only MVN): uncorrelated implies what?

<details><summary>Answer key</summary>

1. Ellipsoids centered at μ; axes along eigenvectors of Σ, lengths ∝ √λᵢ.
2. Need Σ⁻¹ to exist and |Σ| > 0; PSD-but-singular Gaussians live on a lower-dim subspace with no density on ℝᵈ.
3. Axis-aligned ellipse, 2× wider in x₁; a thin cigar along the diagonal y = x.
4. Independence — jointly Gaussian + uncorrelated ⟹ independent (false in general!).
</details>

**Review (10 min):** D11.2 (1-day) · D10.5 (3-day) · D10.3 (1-week) · D7.3 (1-month)

### Day 11.4 — Gaussian conditioning and marginalization
**Resource:** MML §6.5.1–6.5.2 (Marginals and Conditionals of Gaussians)
**Do:** Partition x = (x₁, x₂). Copy out, then re-derive the punchlines: marginals of a Gaussian are Gaussian (just take the block of μ, Σ); conditionals are Gaussian with
`μ_{1|2} = μ₁ + Σ₁₂Σ₂₂⁻¹(x₂ − μ₂)`, `Σ_{1|2} = Σ₁₁ − Σ₁₂Σ₂₂⁻¹Σ₂₁`.
Note: conditional mean is **linear** in the observation; conditional covariance **doesn't depend on the observation**. This single formula runs Gaussian processes, Kalman filters, and linear-Gaussian diffusion posteriors.
**Quiz:**
1. Marginal of x₁ from a partitioned MVN?
2. Write the conditional mean and covariance of x₁ | x₂.
3. Two structural facts about the Gaussian conditional that make it computationally golden?
4. ρ = 0.8, both N(0,1): given x₂ = 2, what is E[x₁ | x₂ = 2] and Var(x₁ | x₂)?

<details><summary>Answer key</summary>

1. `N(μ₁, Σ₁₁)` — read off the blocks.
2. As in the Do block above.
3. Mean linear in x₂; covariance constant (precomputable); both closed-form.
4. `0 + 0.8·1·(2−0)/1 = 1.6`; `1 − 0.8² = 0.36`.
</details>

**Review (10 min):** D11.3 (1-day) · D11.1 (3-day) · D10.4 (1-week) · D7.4 (1-month)

### Day 11.5 — Lab + Checkpoint 11
**Do (lab):** `labs/w11_gaussian.py`:
1. Sample from N(μ, Σ) by hand: Cholesky `Σ = LLᵀ`, then `x = μ + Lz`, z standard normal. Scatter 5k points for 3 different Σ; overlay eigenvector axes.
2. Verify the conditioning formula empirically: among samples with `|x₂ − 2| < 0.05`, check mean and variance of x₁ against Day 11.4's formulas.

**Checkpoint quiz 11:**
1. Get marginal p(x) from a 3×3 joint table — describe the operation.
2. Factor p(a,b,c) with the chain rule in the order c, a, b.
3. Var(X − Y) for correlated X, Y?
4. The uncorrelated-but-dependent example — reproduce it.
5. Why is every covariance matrix PSD? When is it singular (geometrically)?
6. Write the MVN density and name the role of each factor.
7. Level sets of N(0, Σ) with Σ eigen-pairs (9, v₁), (1, v₂): describe precisely.
8. State the Gaussian conditional mean/covariance formulas from memory.
9. Why does "uncorrelated ⟹ independent" hold for jointly Gaussian variables but not in general?
10. How do you sample N(μ, Σ) from standard normals, and which Week-4 factorization does it use?

<details><summary>Checkpoint 11 answer key</summary>

1. Sum each row (or column) — sum out the other variable.
2. `p(c)p(a|c)p(b|a,c)`.
3. `Var X + Var Y − 2Cov(X,Y)`.
4. X ∈ {−1,0,1}, Y = X² (Day 11.2).
5. `aᵀΣa = Var(aᵀX) ≥ 0`; singular when some linear combination is deterministic — the data lies on a lower-dimensional affine subspace.
6. Quadratic form = Mahalanobis distance (shape); |Σ|^{1/2} = volume normalization; (2π)^{d/2} = the 1-D constants accumulated.
7. Ellipses with axis along v₁ three times longer (√9 : √1) than along v₂.
8. `μ₁ + Σ₁₂Σ₂₂⁻¹(x₂−μ₂)`; `Σ₁₁ − Σ₁₂Σ₂₂⁻¹Σ₂₁`.
9. The joint Gaussian density factorizes exactly when Σ is block-diagonal; general joints can hide dependence in higher moments.
10. `x = μ + Lz` with Cholesky Σ = LLᵀ (then Cov(x) = LE[zzᵀ]Lᵀ = Σ).
</details>

**Review (10 min):** D11.4 (1-day) · D11.2 (3-day) · D10.5 (1-week) · D7.5 (1-month)

---

# Week 12 — Limit theorems, MLE preview, and the GATE

**Milestone:** LLN/CLT internalized, first MLE derivations done, and the Stage 1 gate passed.

> **📍 Week 12 at a glance**
> **Builds on:** everything — deliberately. LLN/CLT use W10; MLE uses W6 gradients on W9–10 likelihoods; the gate is W7 backprop end to end.
> **New ideas:** law of large numbers · central limit theorem · maximum likelihood (first contact).
> **In AI:** error bars on every benchmark number, and the realization that cross-entropy training *is* maximum likelihood.
> **Gate week:** Days 3–4 are pure preparation; nothing new is introduced after Day 12.2 on purpose. Trust the runway.

### Day 12.1 — Law of large numbers & central limit theorem
**Resource:** BH §10.2–10.3 (LLN; CLT)
**Do:** State both theorems precisely and contrast them: LLN says *where* the sample mean goes; CLT says *how it fluctuates* on the way (at scale 1/√n). Compute: average of n = 100 i.i.d. Unif(0,1) draws — give the approximate distribution of the mean. Connect to ML: test-set accuracy is a sample mean; its error bars shrink like 1/√n.
**Quiz:**
1. State the (weak) LLN and the CLT.
2. X̄ for 100 i.i.d. Unif(0,1): approximate distribution?
3. Why does 4× more data only halve your error bars?
4. A model's accuracy is measured at 80% on 100 test examples. Rough 95% interval?

<details><summary>Answer key</summary>

1. LLN: X̄ₙ → μ (in probability). CLT: `√n(X̄ₙ − μ)/σ → N(0,1)` in distribution.
2. ≈ N(0.5, (1/12)/100) — std ≈ 0.029.
3. CLT scale is σ/√n — error shrinks with the square root, not linearly.
4. p̂ ± 1.96·√(0.8·0.2/100) ≈ 0.80 ± 0.078 → roughly [72%, 88%]. (Yes, that wide.)
</details>

**Review (10 min):** D11.5 (1-day) · D11.3 (3-day) · D11.1 (1-week) · D8.1 (1-month)

### Day 12.2 — Maximum likelihood: first contact
**Resource:** MML §8.3 (up through Gaussian MLE examples)
**Do:** Derive from scratch (these are Stage 2 previews, do them carefully):
1. Bernoulli MLE: log-likelihood, derivative, `p̂ = (1/n)Σxᵢ`.
2. Gaussian MLE: `μ̂ = x̄`, `σ̂² = (1/n)Σ(xᵢ − x̄)²`.
3. The bridge to Week 7: minimizing cross-entropy = maximizing likelihood of the labels. Write out why for a classifier outputting p(y|x).
**Quiz:**
1. Why maximize **log**-likelihood rather than likelihood?
2. Derive the Bernoulli MLE in 3 lines.
3. The Gaussian MLE for σ² is biased — in which direction, and what's the fix called?
4. Express "minimize cross-entropy loss" as an MLE statement.

<details><summary>Answer key</summary>

1. Same argmax (log is monotone); turns products into sums — analytically and numerically friendlier.
2. `ℓ(p) = Σ[xᵢ log p + (1−xᵢ)log(1−p)]`; `ℓ′ = Σxᵢ/p − (n−Σxᵢ)/(1−p) = 0` → `p̂ = Σxᵢ/n`.
3. Underestimates (divides by n, not n−1); Bessel's correction.
4. The CE loss is `−(1/n)Σ log p_model(yᵢ|xᵢ)` — minimizing it maximizes the conditional log-likelihood of the training labels.
</details>

**Review (10 min):** D12.1 (1-day) · D11.4 (3-day) · D11.2 (1-week) · D8.2 (1-month)

### Day 12.3 — Gate prep I: derive 2-layer backprop by hand
**Resource:** CS231n backprop + neural-net notes; MML §5.6. No copying — derive.
**Do:** For the network `z₁ = W₁x + b₁`, `h = σ(z₁)`, `z₂ = W₂h + b₂`, `p = softmax(z₂)`, loss `L = −Σ yᵢ log pᵢ`:
derive `∂L/∂z₂ = p − y` (you did this Day 7.2), then `∂L/∂W₂ = (p−y)hᵀ`, `∂L/∂b₂ = p−y`, `∂L/∂h = W₂ᵀ(p−y)`, `∂L/∂z₁ = W₂ᵀ(p−y) ⊙ σ′(z₁)`, `∂L/∂W₁ = [∂L/∂z₁]xᵀ`, `∂L/∂b₁ = ∂L/∂z₁`. Annotate the **shape** of every object. Do it once with the notes, once from a blank page.
**Quiz:**
1. Why is `∂L/∂W₂` an outer product, by shape reasoning alone?
2. Where exactly does the elementwise `⊙ σ′(z₁)` come from?
3. Which Week 6/7 identity is `∂L/∂h = W₂ᵀ(p−y)` an instance of?
4. For a batch of B examples, what changes in these formulas?

<details><summary>Answer key</summary>

1. L scalar, W₂ is k×m → gradient must be k×m; the only product of `∂L/∂z₂` (k×1) and h (m×1) with that shape is `(p−y)hᵀ`.
2. Chain rule through the elementwise σ: its Jacobian is diagonal, and multiplying by a diagonal = elementwise product.
3. Jacobian of `z₂ = W₂h` w.r.t. h is W₂; pulling the gradient back multiplies by the transpose: `J ᵀ∇`.
4. Stack examples as columns (or rows): gradients become `(P−Y)Hᵀ/B` etc. — same formulas, averaged over the batch.
</details>

**Review (10 min):** D12.2 (1-day) · D11.5 (3-day) · D11.3 (1-week) · D8.3 (1-month)

### Day 12.4 — Gate prep II: NumPy implementation + gradient check
**Resource:** your Week 6 gradient checker
**Do:** `gate/two_layer_net.py`: implement forward + backward for the Day 12.3 network (pure NumPy, batched). Check EVERY parameter gradient against central differences: max relative error must be < 1e-6 (use float64). Then train it on `sklearn.datasets.make_moons` or `load_digits` for a few hundred GD steps and watch the loss drop — your Week 8 knowledge picks the learning rate.
**Quiz:**
1. Relative-error formula for comparing analytic vs numerical gradients?
2. Why float64 for gradient checking?
3. Your loss plateaus immediately at `log(num_classes)`. What does that value mean and what do you check?
4. Training loss oscillates wildly. Week 8 diagnosis?

<details><summary>Answer key</summary>

1. `|a − n| / max(|a|, |n|, tiny)` — element-wise, take the max.
2. Central differences need ~1e-5 perturbations; float32 noise (~1e-7 relative) would swamp the comparison.
3. It's the loss of uniform random guessing (−log(1/C)); check that gradients actually flow (shapes, σ′ not saturated, learning rate not 0, labels aligned).
4. Learning rate too high relative to the local curvature (η > 2/λ_max regime) — reduce it or normalize inputs.
</details>

**Review (10 min):** D12.3 (1-day) · D12.1 (3-day) · D11.4 (1-week) · D8.4 (1-month)

### Day 12.5 — 🚪 STAGE 1 GATE
No new material. Run the gate, closed book.

**Part A — Blank-page derivation (45 min).** Re-derive all seven backprop quantities of Day 12.3 with shapes annotated, from a blank sheet.
*Pass bar: all formulas correct, all shapes correct, the `p − y` step derived rather than quoted.*

**Part B — Verified implementation (already built Day 12.4).**
*Pass bar: gradient check < 1e-6 on all parameters; training loss demonstrably decreases.*

**Part C — Closed-book mini-exam (30 min, 8 questions):**
1. State the spectral theorem and explain what the eigendecomposition of a covariance matrix tells you about data.
2. Derive the normal equations for least squares and name the geometric principle.
3. SVD: state it, and use it to define the best rank-k approximation and its error.
4. Derive the first principal component via the Lagrangian.
5. GD on `½xᵀQx`: derive the convergence condition on η and define the condition number's role.
6. Medical-test Bayes problem with fresh numbers: prevalence 2%, sensitivity 90%, specificity 95% — P(disease | +)?
7. State CLT and use it: 95% interval for accuracy 0.9 measured on 400 samples.
8. Derive the Bernoulli MLE and explain in one sentence the cross-entropy ↔ MLE link.

<details><summary>Mini-exam answer key</summary>

1. Symmetric A = QΛQᵀ, Q orthogonal, Λ real. Covariance: eigenvectors = principal axes of the data cloud, eigenvalues = variances along them.
2. Residual ⊥ C(A) → `AᵀAx̂ = Aᵀb`; least-squares fit = orthogonal projection of b onto the column space.
3. `A = UΣVᵀ` (orthogonal U, V; σ₁ ≥ … ≥ 0). `A_k = Σᵢ≤k σᵢuᵢvᵢᵀ`; `‖A − A_k‖₂ = σ_{k+1}` (Eckart–Young).
4. `max wᵀSw  s.t. ‖w‖=1` → `L = wᵀSw − λ(wᵀw−1)` → `Sw = λw` → top eigenvector, variance λ₁.
5. Per-eigendirection factor `1 − ηλᵢ`; need `η < 2/λ_max`; rate at best step `(κ−1)/(κ+1)`, κ = λ_max/λ_min.
6. `(0.02·0.9)/(0.02·0.9 + 0.98·0.05) = 0.018/0.067 ≈ 0.269` ≈ **27%**.
7. `√n(X̄−μ)/σ → N(0,1)`; interval `0.9 ± 1.96√(0.9·0.1/400) ≈ 0.9 ± 0.029`.
8. `p̂ = Σxᵢ/n` (derivation as Day 12.2); CE loss = negative mean log-likelihood, so minimizing CE = MLE.
</details>

**Scoring:** Part A is pass/fail per the bar above. Part C: ≥ 80% (≥ 6.5/8, partial credit fine).
**Pass →** check the Stage 1 boxes in [MASTER-TRACKER.md](MASTER-TRACKER.md), record the gate result, and ask Claude to expand Stage 2 to full daily detail.
**Fail →** log weak areas in the Remediation log; spend 2–4 targeted days on them; re-attempt with fresh numbers (Claude will generate a variant exam).

**Review (10 min):** D12.4 (1-day) · D12.2 (3-day) · D11.5 (1-week) · D8.5 (1-month)

