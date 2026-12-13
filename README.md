# Nutrime

An AI Agent Skill for autonomous, data-grounded nutrition coaching, body composition tracking, validated meal planning, and offline progress visualization.

Nutrime analyzes periodic check-in folders (`input-YYYY-MM-DD/`), estimates body fat percentage and TDEE, **autonomously decides whether to bulk, cut, or maintain**, generates a macro-validated print-ready HTML meal plan, logs longitudinal history, and updates a self-contained HTML progress dashboard—all locally in your workspace.

---

## Features

- **Autonomous Phase Decisions:** Evaluates your gap to goal Lean Body Mass (LBM) and Body Fat %, seasonal timing (e.g., peaking lean for summer), body fat guardrails, and biofeedback to decide between **Bulk**, **Cut**, or **Maintain**—with a clear rationale every check-in.
- **Empirical TDEE Calibration:** Starts with US Navy body fat estimation (cross-checked against optional progress photos) and Katch-McArdle BMR, then overrides formula estimates with real-world weight trends vs. actual calorie intake as history grows.
- **Validated Meal Plans (±3%):** Builds practical meal plans around your food preferences, exclusions, meal frequency, and training/rest day splits, and verifies every plan with [`scripts/validate_macros.py`](scripts/validate_macros.py) before export.
- **Print-Ready HTML Meal Plans:** Outputs clean, self-contained HTML meal plans with `@media print` styling so you can print or save to PDF directly from any browser.
- **Offline Progress Dashboard:** Automatically maintains a root-level `progress-dashboard.html` with zero external CDN dependencies—featuring inline SVG trend charts, dual KPI comparisons (vs. previous check-in and vs. Day 1), distance-to-goal progress bars, a motivational coaching narrative, and links to past meal plans.
- **Privacy-First Local Workflow:** Measurements, check-in notes, progress photos, logs, and dashboards remain strictly in your local tracking directory.

---

## Requirements

- Any AI coding/agent harness supporting the `SKILL.md` Agent Skills format (e.g., Antigravity, Claude Code, Codex, Gemini CLI, Cursor).
- **Python 3.9+** (standard library only—no external packages required) to run `scripts/validate_macros.py`.

---

## Installation

Clone this repository into your agent's skills directory:

```bash
# Generic / cross-agent skills directory
git clone https://github.com/imacellone/nutrime.git ~/.agents/skills/nutrime
```

Or clone into the specific skills directory used by your agent (for example, `~/.claude/skills/nutrime`, `~/.gemini/antigravity/skills/nutrime`, or `.agents/skills/nutrime` inside your personal tracking folder).

> **Tip:** Keep your personal nutrition tracking workspace in a separate directory (e.g., `~/nutrime-log/`) so your private data stays independent from the skill repository. If you ever test inside the cloned repo, `.gitignore` already excludes personal files (`profile.md`, `objective.md`, `input-*/`, `output-*/`, `history/`, `progress-dashboard.html`, and image/video files).

---

## Quick Start

### 1. Create Your Workspace

Create a directory for your nutrition logs and open your AI agent there:

```bash
mkdir ~/nutrime-log && cd ~/nutrime-log
```

### 2. Set Up `profile.md` and `objective.md`

Either ask your agent *"Set up my Nutrime workspace"* (it will copy starter templates from [`assets/`](assets/) for you) or copy them manually:

```bash
cp ~/.agents/skills/nutrime/assets/profile.example.md ./profile.md
cp ~/.agents/skills/nutrime/assets/objective.example.md ./objective.md
```

Edit both files with your stats, activity level, meal frequency, food preferences/exclusions, and physique goals.

### 3. Add a Check-In Folder

Create a dated folder named `input-YYYY-MM-DD/` containing a notes file (e.g., `notes.md`) and optional progress photos:

```markdown
<!-- input-2026-04-12/notes.md -->
# Check-In 2026-04-12

- **Weight:** 81.4 kg (morning, fasted)
- **Neck:** 39.5 cm
- **Waist:** 84.0 cm (at navel)
- **Training:** 4x/week hypertrophy, hit PRs on incline press and RDL
- **Digestion / Gut:** Good overall; oats feel slightly heavy pre-workout
- **Hunger & Energy:** Mild afternoon hunger on training days, high energy in the gym
- **Adherence:** ~95% over the past two weeks
```

### 4. Run Your Check-In

Ask your agent:

- *"Run my Nutrime check-in"*
- *"Analyze my latest check-in and update my meal plan"*
- *"Evaluate my physique progress for `input-2026-04-12`"*

### 5. View Your Deliverables

After the check-in finishes, open:
- `output-YYYY-MM-DD/meal-plan-YYYY-MM-DD.html` — print or save to PDF from your browser.
- `output-YYYY-MM-DD/progress-review.md` — detailed coaching analysis and phase rationale.
- `progress-dashboard.html` — your live longitudinal dashboard with SVG charts and full history.

---

## Workspace Layout

Over time, your personal tracking workspace looks like this:

```text
~/nutrime-log/
├── profile.md                          # Static profile, preferences, and meal schedule
├── objective.md                        # Long-term physique goal and seasonal timing
├── progress-dashboard.html             # Auto-updated offline dashboard (inline SVG charts)
├── input-2026-04-12/                   # Your check-in data
│   ├── notes.md                        # Weight, tape measurements, biofeedback, training notes
│   └── front.jpg                       # Optional progress photos
├── history/
│   ├── log.csv                         # Structured longitudinal dataset
│   └── 2026-04-12.md                   # Calculation breakdown & phase reasoning
└── output-2026-04-12/
    ├── progress-review.md              # Coaching summary & biofeedback takeaways
    └── meal-plan-2026-04-12.html       # Validated, print-ready HTML meal plan
```

---

## Methodology & Guardrails

| Component | Approach |
| :--- | :--- |
| **Body Fat %** | **US Navy Method** (neck, waist, height; plus hip for females), visually cross-checked against progress photos when provided. |
| **BMR** | **Katch-McArdle** (`370 + 21.6 × LBM_kg`) when BF% is known; falls back to **Mifflin-St Jeor** otherwise. |
| **TDEE** | `BMR × activity_factor` (`1.2`–`1.9`) on baseline; empirically adjusted from actual weight trends vs. prior intake on subsequent check-ins. |
| **Bulk Surplus** | `+200` to `+350 kcal/day` above TDEE. |
| **Cut Deficit** | `-300` to `-500 kcal/day` below TDEE (targeting `0.5%–0.75%` body weight loss/week). |
| **Protein** | `1.8` to `2.2 g/kg` of body weight. |
| **Fat** | Minimum `0.7 g/kg` of body weight (never below). |
| **Carbohydrates** | Remaining calories: `(target_kcal - protein_g × 4 - fat_g × 9) / 4`. |
| **Rate-of-Change Limit** | Avoids week-to-week swings larger than `±300 kcal` unless correcting a tracking error. |
| **Bulk BF% Ceiling** | Transitions to a cut around `18%–20%` BF (males) or `26%–28%` BF (females), unless overridden in `objective.md`. |

---

## Repository Structure

```text
nutrime/
├── SKILL.md                      # Agent skill specification and coaching workflow
├── assets/
│   ├── profile.example.md        # Starter template for user profile
│   └── objective.example.md      # Starter template for fitness objective
├── scripts/
│   └── validate_macros.py        # Standalone Python macro & calorie validator (±3%)
├── .gitignore                    # Guardrails to keep personal data & photos out of git
└── README.md
```

---

## Disclaimer

Nutrime is a personal fitness tracking and meal-planning automation tool intended for general informational purposes only. It is not medical advice and does not replace a registered dietitian or healthcare professional.
