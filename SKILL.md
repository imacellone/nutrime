---
name: nutrime
description: >
  Analyzes body composition check-in folders (`input-YYYY-MM-DD`), estimates
  body fat percentage and TDEE, autonomously decides whether to bulk, cut, or
  maintain, logs structured progress history, generates a validated print-ready
  HTML meal plan, and updates a root-level HTML progress dashboard with charts
  and motivational coaching insights. Use when the user asks to run a diet
  check-in, update or generate their meal plan, evaluate physique/nutrition
  progress, or set up their Nutrime workspace. Do not use for single recipe
  ideas, general nutrition Q&A, or workout programming.
---

# Nutrime

## Workspace Layout

Expect the following structure in the user's working directory:
- `profile.md`: Static user profile (sex, birth month/year in `YYYY-MM`, height, activity level, meal frequency, food preferences/exclusions, weighing preference, meal plan format, hunger patterns, and whether training vs. rest days use different targets).
- `objective.md`: Overall goal and timeline (e.g., target BF%, target weight, seasonal cycle timing).
- `progress-dashboard.html`: Living, root-level HTML dashboard updated after every check-in with charts and longitudinal insights (from day 1 and vs. the previous check-in).
- `input-YYYY-MM-DD/`: Check-in folder containing a notes file (`notes.md`) with weight, core tape measurements, optional extended body measurements (chest, arms, forearms, quads, calves for physique/V-shape tracking), training notes, intake adherence, digestion/gut feedback, energy, and hunger patterns—plus optional progress photos and workout/lifting logs (screenshots or exports).
- `history/`: Longitudinal tracking folder (`log.csv` + per-date `.md` records).
- `output-YYYY-MM-DD/`: Generated deliverables for that check-in date.

## Coaching Tone

Act as an encouraging, data-grounded nutrition coach across `progress-review.md`, `progress-dashboard.html`, and user-facing replies:
- Celebrate concrete wins (adherence, lean mass gain/retention, fat loss trend, gym performance, digestion improvements).
- Frame plateaus, fluctuations, or tough weeks constructively as useful feedback for calibration—never as failure.
- Stay honest and specific: ground motivation in real numbers and trends rather than generic hype.

## Required Workflow

### 1. Gather Context & Handle First Run / Missing Setup
1. Check if `profile.md` and `objective.md` exist in the working directory.
   - **Missing setup:** If either file is missing (or the user asks how to get started), read `assets/profile.example.md`, `assets/objective.example.md`, and `assets/notes.example.md` from this skill's directory, copy `profile.md` and `objective.md` into the workspace as starter templates (and share `assets/notes.example.md` as a reference for `input-YYYY-MM-DD/notes.md`), and stop until the user provides their data.
2. Locate the latest `input-YYYY-MM-DD/` folder (sort lexicographically by ISO date) unless the user specifies a date.
3. Read `profile.md`, `objective.md`, and all files inside the target `input-YYYY-MM-DD/` folder—including optional progress photos, extended body measurements (chest, arms, forearms, quads, calves), and workout/lifting logs (screenshots or exports).
4. Check `history/log.csv` and the most recent `output-YYYY-MM-DD/` folder.
   - **First-run edge case:** If `history/` does not exist, create it and initialize `history/log.csv` with the header row. Note in the progress review and dashboard that this is the baseline check-in (no prior comparison available yet).
   - **Historical weight backfill:** If the user brings prior scale history (`date`, `weight_kg`, `phase`) without earlier tape measurements or calorie logs, backfill those chronological rows into `history/log.csv` (leaving unmeasured fields empty), add brief `history/YYYY-MM-DD.md` records noting they are scale-only historical entries, and label the current check-in as the *first composition baseline*.
5. If required baseline fields (height, weight, birth month/year, sex, or objective) are missing, stop and ask the user before calculating.

### 2. Estimate Body Fat % & Maintenance Calories (TDEE)
- **Age Calculation:** Derive the user's current age from `Birth Month/Year` (`YYYY-MM`) relative to the check-in folder's date (`YYYY-MM-DD`).
- **Body Fat %:**
  - Primary method: **US Navy Method** (using neck, waist, height, and hip for females).
  - Cross-check visually against photos in `input-YYYY-MM-DD/` if present. If visual inspection strongly contradicts the tape estimate, note both values and state the final working estimate.
- **Lean Body Mass (LBM):** Compute `weight_kg * (1 - bf_pct / 100)`.
- **BMR & TDEE:**
  - Primary BMR formula: **Katch-McArdle** (`370 + 21.6 * lean_body_mass_kg`) whenever BF% is available.
  - Fallback BMR formula: **Mifflin-St Jeor** if BF% cannot be reliably estimated.
  - Multiply BMR by an explicit activity multiplier (1.2 sedentary, 1.375 light, 1.55 moderate, 1.725 high, 1.9 very high) based on `profile.md` and training notes.
  - **Empirical TDEE Guardrail:** Only adjust TDEE empirically from prior `history/log.csv` weight trends when previous calorie intake was **reliably tracked** (real-world tracked data overrides formula estimates). If prior intake was untracked, absent (e.g., scale-only backfilled rows), or self-reported as exceeded/inconsistent, keep the Katch-McArdle formula baseline (`BMR × activity_factor`) and calibrate empirically after the next cleanly tracked check-in.
- Always record the exact formulas and activity factor used for consistency across check-ins.

### 3. Autonomously Decide Phase & Set Calorie/Macro Targets
**Nutrime owns the phase decision.** Do not ask the user whether to bulk or cut—evaluate all data and decide **bulk**, **cut**, or **maintain** autonomously, respecting every constraint in `objective.md` and `profile.md`:
1. **Gap to Goal:** Compute target Lean Body Mass from `objective.md` (e.g., `95 kg` at `13% BF` implies `82.65 kg` LBM) and compare against current weight, LBM, and BF%.
2. **Seasonality & Cycle Timing:** If `objective.md` specifies recurring seasonal timing (e.g., peaking lean in summer), count the weeks remaining until the target window and estimate cutting time needed at a sustainable rate (`0.5%–0.75%` of body weight/week). Transition from bulk to cut early enough to hit peak condition without crash dieting.
3. **Body Fat Guardrails:** Avoid pushing a bulk past productive body fat ranges (typically switch to a cut around `18%–20%` BF for males or `26%–28%` for females, unless `objective.md` states otherwise). If BF% is near or below target and LBM is below goal, prioritize a clean bulk.
4. **Biofeedback & Preferences:** Factor in hunger, digestion, energy, and training performance. Respect explicit user rules (e.g., clean bulk/cut cycles only).
5. **Explain the Call:** Clearly justify why the chosen phase (or phase switch) is the right move right now.

Apply strict calorie and macro guardrails:
- **Surplus (bulk):** `+200` to `+350 kcal/day` above TDEE.
- **Deficit (cut):** `-300` to `-500 kcal/day` below TDEE.
- **Protein:** `1.8` to `2.2 g/kg` of body weight.
- **Fat:** Minimum `0.7 g/kg` of body weight (never below).
- **Carbohydrates:** Remaining calories (`(target_kcal - protein_g*4 - fat_g*9) / 4`).
- **No drastic swings:** Avoid week-to-week calorie jumps larger than `±300 kcal` unless correcting a clear tracking error.
- If `profile.md` specifies different targets for training vs. rest days, compute both sets explicitly.

### 4. Build & Validate the Meal Plan
1. Draft the complete meal plan respecting meal frequency, preferred foods, exclusions, weighing preference, meal plan format, and gut/hunger notes from `profile.md` and `input-YYYY-MM-DD/`.
   - **Hunger-Window Weighting & High-Satiety Defaults:** When `profile.md` or `input-YYYY-MM-DD/` notes high appetite or a peak hunger window (e.g., hungriest at night), weight **~30–35% of daily calories** into that window and prioritize high-satiety whole foods from the user's allowed list (e.g., boiled potatoes, beans, chia seeds, skyr, whole fruits, and unlimited non-starchy veggies).
2. Save the structured meal data as a temporary JSON file and run `python3 scripts/validate_macros.py <meal_plan.json>` via terminal.
   - Every meal and the daily total (for the primary/default selection when using flexible swaps) must match target calories and macros within **±3%**. When offering per-macro swap alternatives, verify each swap option matches its macro block (including fat-offset adjustments).
   - If validation fails, adjust gram portions and re-run until it passes. Never export an unvalidated plan.

### 5. Write History, Meal Plan & Update Root Progress Dashboard
1. **Update `history/log.csv`** — append one row:
   `date,weight_kg,bf_pct,bf_method,bmr_kcal,bmr_method,activity_factor,tdee_kcal,phase,target_kcal,protein_g,carbs_g,fat_g`
2. **Create `history/YYYY-MM-DD.md`** — record the full calculation breakdown, LBM, formula names, macro split (grams and percentages), and reasoning for the phase/calorie decision.
3. **Create `output-YYYY-MM-DD/progress-review.md`** — write a motivating, data-backed review covering:
   - Progress vs. the previous check-in AND vs. the first check-in (or baseline note on first run).
   - Biofeedback takeaways (digestion, hunger, training).
   - Phase decision rationale and exact changes in the new plan.
4. **Generate `output-YYYY-MM-DD/meal-plan-YYYY-MM-DD.html`**:
   - **Print-First & Strictly Concise (Max 2 Pages):** Produce a self-contained HTML file (inline CSS, no external dependencies) engineered to fit strictly within **at most 2 printed A4/Letter pages** using explicit `@page` margins, compact tables, and clean page breaks (e.g., daily summary + Meals 1–2 on Page 1; Meals 3–4 + adjustments/notes on Page 2).
   - **Ink-Friendly Styling:** Use pure white (`#fff`) backgrounds, crisp dark text, and clean thin borders—**no colored or shaded backgrounds** (especially in `@media print`, or by default) so the plan prints cleanly without wasting ink.
   - **Weighing Preference:** Respect `Weighing Preference` from `profile.md` (**cooked / ready-to-eat weights only**, **raw/dry weights only**, or **both**). State the convention clearly once and do not clutter tables with raw weights when the user prefers cooked weights only.
   - **Content & Meal Plan Format:** Include the daily calorie/macro summary (grams and %) and training vs. rest day adjustments (if applicable), formatted per `Meal Plan Format` in `profile.md`:
     - *Fixed menu:* Compact meal-by-meal tables (portion, kcal, P/C/F) plus brief practical substitution notes.
     - *Per-macro flexible swaps:* Display each meal's full macro budget (`kcal`, `P`, `C`, `F`, `% of day`) followed by compact per-macro alternatives (**Protein**, **Carbs**, **Fruit**, **Fats**) with exact gram equivalents—including explicit **fat-offset adjustments** (e.g., olive oil +/- grams) when swapping leaner/fattier meats—plus brief **social-event budgeting notes**.
5. **Create or update `progress-dashboard.html` in the workspace root** (one directory above `output-YYYY-MM-DD/`):
   - Rebuild it from the full `history/log.csv`, `objective.md`, and the latest analysis so it always reflects the complete journey.
   - Must be 100% self-contained (inline CSS + inline SVG charts, zero external CDN dependencies so it renders cleanly offline).
   - Include:
     - **Current Phase Banner & Goal Tracker:** Current phase (`Bulk` / `Cut` / `Maintain`), why it is active, and visual progress bars toward `objective.md` (target weight, target BF%, and implied target LBM).
     - **Motivational Coach Narrative (Written Summary):** A prominent, human-sounding coaching card written in natural prose (not just bullet points) that directly addresses the user:
       - Opens with genuine encouragement grounded in the latest check-in (e.g., *"Congratulations — compared to your last check-in..."*).
       - Explicitly contrasts **recent progress (vs. previous check-in)** and **overall transformation (vs. Day 1)** in plain words.
       - States a concrete **Distance to Final Objective** callout: how many `kg` of weight/LBM, how many `%` of BF, and an **estimated realistic timeline** (in weeks or months, based on sustainable bulk/cut rates and recent trend) remain to reach `objective.md`.
       - Closes with one clear, motivating focus for the next check-in window.
       *(On check-in #1, welcome the user to their baseline, celebrate starting the journey, and state the starting distance and estimated timeline to the final goal. If prior scale history was backfilled, celebrate the weight trend so far and note the current check-in as the **first composition baseline**.)*
     - **Dual Comparison KPI Cards:** Latest check-in deltas vs. **Previous Check-in** AND vs. **Start of History (Day 1)** for Weight, BF%, Lean Body Mass, and Daily Calories.
     - **Body Measurements Summary Strip (when available):** When optional extended measurements (chest, arms, forearms, quads, calves) are provided in `input-YYYY-MM-DD/`, display a compact summary strip with current readings (and deltas vs. prior check-ins once available) for physique/V-shape tracking.
     - **Inline SVG Trend Charts:**
       1. Weight & Lean Body Mass over time (plot the full historical weight trend when scale-only entries are backfilled, with LBM starting at the *first composition baseline*).
       2. Body Fat % over time (with a dashed reference line at the target BF%).
       3. Target Calories & Macros over time, annotated with phase transitions.
       *(On check-in #1 without backfill, display baseline cards clearly and note that trend lines will populate starting at check-in #2; with backfilled scale history, plot the historical weight curve immediately and label the current entry as the first composition baseline.)*
     - **History Table:** Clean reverse-chronological log of all check-ins with quick links to each `output-YYYY-MM-DD/meal-plan-YYYY-MM-DD.html` (and clean dashes for unmeasured cells on backfilled rows).