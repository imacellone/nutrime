# Nutrime

[![License: PolyForm Noncommercial 1.0.0](https://img.shields.io/badge/License-PolyForm%20Noncommercial%201.0.0-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](scripts/validate_macros.py)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-0f766e.svg)](SKILL.md)

An AI Agent Skill for autonomous, data-grounded nutrition coaching, body composition tracking, validated meal planning, and offline progress visualization.

Nutrime analyzes periodic check-in folders (`input-YYYY-MM-DD/`), estimates body fat percentage and TDEE, **autonomously decides whether to bulk, cut, or maintain**, generates a macro-validated print-ready HTML meal plan, logs longitudinal history, and updates a self-contained HTML progress dashboard—all locally in your workspace.

---

## Preview

### Offline Progress Dashboard (`progress-dashboard.html`)

![Nutrime Offline Progress Dashboard](docs/dashboard.png)

### 2-Page Ink-Friendly Printable Meal Plan (`meal-plan-YYYY-MM-DD.html`)

![Nutrime 2-Page Ink-Friendly Meal Plan](docs/mealplan.png)

---

## Features

- **Autonomous Phase Decisions:** Evaluates your gap to goal Lean Body Mass (LBM) and Body Fat %, seasonal timing (e.g., peaking lean for summer), body fat guardrails, and biofeedback to decide between **Bulk**, **Cut**, or **Maintain**—with a clear rationale every check-in.
- **Empirical TDEE Calibration (With Untracked-Intake Guardrail):** Starts with US Navy body fat estimation (cross-checked against optional progress photos) and Katch-McArdle BMR, then overrides formula estimates with real-world weight trends *only* when previous calorie intake was reliably tracked—preventing bad calibrations after untracked or inconsistent periods.
- **Validated Meal Plans (±3%) & Hunger-Window Weighting:** Builds practical meal plans around your food preferences, exclusions, meal frequency, weighing preference (`cooked`, `raw`, or `both`), and training/rest day splits. Automatically weights ~30–35% of daily calories into peak hunger windows using high-satiety whole foods (boiled potatoes, beans, chia seeds, skyr, whole fruits, unlimited non-starchy veggies), and verifies every plan with [`scripts/validate_macros.py`](scripts/validate_macros.py) before export.
- **2-Page Ink-Friendly Printable HTML Meal Plans & Flexible Macro Swaps:** Outputs strictly concise (max 2 printed A4/Letter pages), self-contained HTML meal plans with pure white (`#fff`) ink-friendly styling and clean page breaks. Supports both fixed menus and **per-macro flexible swaps**—showing each meal's full macro budget alongside gram-equivalent Protein, Carb, Fruit, and Fat alternatives (with explicit fat-offset adjustments for leaner/fattier meats) plus social-event budgeting notes.
- **Offline Progress Dashboard, Extended Measurements & Historical Backfill:** Automatically maintains a root-level `progress-dashboard.html` with zero external CDN dependencies—featuring inline SVG trend charts, dual KPI comparisons (vs. previous check-in and vs. Day 1), distance-to-goal progress bars, a motivational coaching narrative, a compact **Body Measurements Summary Strip** (when optional chest, arm, forearm, quad, and calf tape readings are provided), workout log awareness, and **historical scale backfill** so prior weigh-ins plot cleanly ahead of your *first composition baseline*.
- **Privacy-First Local Workflow:** Measurements, check-in notes, progress photos, workout logs, history, and dashboards remain strictly in your local tracking directory.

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

Edit both files with your stats, activity level, meal frequency, weighing preference, meal plan format (fixed vs. per-macro flexible swaps), hunger patterns, food preferences/exclusions, and physique goals.

### 3. Add a Check-In Folder

Create a dated folder named `input-YYYY-MM-DD/` containing a notes file (see [`assets/notes.example.md`](assets/notes.example.md) for a full starter template including optional extended measurements and prior scale backfill), plus optional progress photos and workout/lifting logs (screenshots or exports):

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
│   ├── notes.md                        # Weight, core & optional extended measurements, biofeedback, backfill
│   ├── front.jpg                       # Optional progress photos
│   └── training-log.png                # Optional workout/lifting log screenshots or exports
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
| **TDEE** | `BMR × activity_factor` (`1.2`–`1.9`) on baseline; empirically adjusted from actual weight trends *only* when prior intake was reliably tracked (otherwise retains the Katch-McArdle baseline). |
| **Hunger Weighting** | Weights ~30–35% of daily calories into reported peak hunger windows with high-satiety whole-food defaults. |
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
│   ├── profile.example.md        # Starter template for user profile & meal plan preferences
│   ├── objective.example.md      # Starter template for fitness objective
│   └── notes.example.md          # Starter template for check-in notes, extended tape & scale backfill
├── docs/
│   ├── dashboard.png             # Sample offline progress dashboard preview
│   └── mealplan.png              # Sample 2-page ink-friendly meal plan preview
├── scripts/
│   └── validate_macros.py        # Standalone Python macro & calorie validator (±3%)
├── .gitignore                    # Guardrails to keep personal data & photos out of git
├── LICENSE                       # PolyForm Noncommercial License 1.0.0
└── README.md
```

---

## Author

Created by **Italo Macellone** ([@imacellone](https://github.com/imacellone)).

---

## License

Required Notice: Copyright 2026 Italo Macellone (https://github.com/imacellone/nutrime)

Nutrime is licensed under the [PolyForm Noncommercial License 1.0.0](LICENSE).

- **Personal & Non-Commercial Use:** Free to use, modify, and run for your own personal fitness tracking.
- **Commercial Use & Redistribution:** Coaching businesses, client-facing deployments, SaaS integrations, and reselling or repackaging this skill require a separate commercial license.

---

## Disclaimer

Nutrime is an automated calculation, planning, and formatting workflow intended solely for general informational, educational, and personal fitness tracking purposes. It does **not** constitute medical advice, clinical nutrition therapy, diagnosis, or treatment, and does not replace a physician, registered dietitian, or other qualified healthcare professional. All calorie, macro, body-composition, and phase outputs are formula- and heuristic-based estimates; you are solely responsible for verifying the accuracy and suitability of any meal plan for your personal health, allergies, and medical conditions, and for consulting a qualified professional before making dietary or training changes.
