# self-study-math-for-ai

A trackable, quiz-driven, spaced-repetition learning system. End goal: **read current AI research papers and derive the math yourself.**

## Files

| File | What it is |
|---|---|
| [index.html](index.html) | **Visual dashboard** — progress rings, next-up card, checkpoint-score chart, and a browsable view of every session: weeks as collapsible cards, each day as a structured card (📖 Resource / ✏️ Do / ❓ Quiz / 🔁 Review chips), answer keys collapsed until clicked. Open directly (embedded snapshot) or `python3 -m http.server` for an always-live view. Day-jump box: type `3.2`. On Android Chrome, the standalone file can also save local progress in browser storage. |
| `build_dashboard.py` | Regenerates `index.html`'s embedded snapshot. Re-run after the tracker changes (only needed for the double-click workflow; the http.server workflow is always live). |
| [MASTER-TRACKER.md](MASTER-TRACKER.md) | Checkboxes for every milestone, progress log, checkpoint scores, gate records, remediation log. **The single source of truth for where you are.** |
| [stage-1-core-foundations.md](stage-1-core-foundations.md) | **Full daily detail** (Week 0 + 12 weeks × 5 sessions): linear algebra → multivariable calculus → probability. Starts with "Week 0 — Start Here": notation table, background self-check, Python setup, and study method. |
| [stage-2-ml-math-layer.md](stage-2-ml-math-layer.md) | Outline: statistics/inference, convex optimization, information theory (10 weeks). |
| [stage-3-classical-ml.md](stage-3-classical-ml.md) | Outline: Bishop/Murphy classical ML + NumPy implementations (10 weeks). |
| [stage-4-deep-learning.md](stage-4-deep-learning.md) | Outline: training math, transformers, VAEs/diffusion, RL (12 weeks). |
| [stage-5-research-fluency.md](stage-5-research-fluency.md) | Outline: high-dim probability, NTK, optimal transport, weekly arXiv reads (12+ weeks). |

Working directories you'll create as you go: `labs/` (weekly lab scripts), `gate/` (gate artifacts), `papers/` (Stage 5 reading notes).

## Android standalone progress

You can copy `index.html` to Android and open it in Chrome with no server. The dashboard has a browser-local progress layer:

- Tap **Mark done** on a day card to save that session locally.
- Use **Log progress on this device** on the Overview page to save or update date, day, quiz scores, checkpoint score, and notes.
- Tap tracker checkboxes to store local milestone changes.
- Use **Export backup** to copy the local progress JSON if you want a manual backup.

This does not edit `MASTER-TRACKER.md`. It is saved in Android Chrome's site data for that HTML file and persists as long as you keep using the same browser and do not clear that site data.

## Daily ritual (with Claude)

0. **First time only:** do "Week 0 — Start Here" at the top of Stage 1 (~45 min: notation table, background self-check, Python setup, how-to-study method).
1. Open a session and say which day you're on: **"Day 3.2"**.
2. Claude quizzes you on the day's **Review** topics first — interactively, answers hidden until you attempt.
3. Claude walks you through the session: resource → "Do" task → daily quiz (also interactive).
4. Claude logs date + scores in MASTER-TRACKER.md.
5. Day 5s end with a 10-question checkpoint. **< 70% → remediation day before the next week.**

Other commands worth knowing:
- *"expand Stage N to full daily detail"* — after passing a gate, converts the next outline into Stage-1-style daily sessions.
- *"generate a variant checkpoint for week W"* — fresh questions after a remediation day.
- *"I only have 45 minutes"* — Claude compresses the session (review quiz + reading; the Do task rolls to the next day).
- *"run my gate"* — Claude administers the gate closed-book and grades against the rubric.

## Design notes

- **Week 0 on-ramp + per-week "📍 at a glance" boxes** — every week states what it builds on, what's new, why it matters in AI, and a "feeling lost?" fallback resource, so no week silently assumes more than the last one taught.
- **Spaced repetition** at 1-day / 3-day / 1-week / 1-month intervals (in study days: sessions g−1, g−3, g−5, g−20), precomputed into every session's Review block — clickable chips in the dashboard.
- **Self-contained quizzes**: answer keys live in collapsed blocks — usable without Claude too.
- **Gates are blocking**: each stage ends with an assessment you must pass; the bars are written down so they can't quietly soften.
- Stage 1 is fully expanded; Stages 2–5 stay at milestone level until you reach them, so the plan can adapt to what the earlier weeks reveal about your pace and gaps.
