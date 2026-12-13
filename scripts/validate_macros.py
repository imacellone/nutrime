#!/usr/bin/env python3
"""Validates that meal plan items sum up to daily calorie and macro targets (±3%)."""

import json
import sys

TOLERANCE = 0.03


def validate(plan: dict) -> list[str]:
    errors = []
    targets = plan["targets"]

    totals = {"protein_g": 0.0, "carbs_g": 0.0, "fat_g": 0.0, "kcal": 0.0}
    for meal in plan["meals"]:
        for item in meal["items"]:
            p, c, f = item["protein_g"], item["carbs_g"], item["fat_g"]
            calc_kcal = p * 4 + c * 4 + f * 9
            if abs(calc_kcal - item["kcal"]) > max(15, item["kcal"] * 0.08):
                errors.append(
                    f"Item '{item['name']}' kcal ({item['kcal']}) != 4P+4C+9F ({calc_kcal:.0f})"
                )
            totals["protein_g"] += p
            totals["carbs_g"] += c
            totals["fat_g"] += f
            totals["kcal"] += item["kcal"]

    for key in ("kcal", "protein_g", "carbs_g", "fat_g"):
        target = targets[key]
        actual = totals[key]
        diff_pct = abs(actual - target) / target if target else 0
        if diff_pct > TOLERANCE:
            errors.append(
                f"{key}: actual {actual:.1f} vs target {target:.1f} (diff {diff_pct*100:.1f}% > 3%)"
            )

    return errors


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: validate_macros.py <meal_plan.json>")
        sys.exit(2)

    with open(sys.argv[1], encoding="utf-8") as fh:
        data = json.load(fh)

    errs = validate(data)
    if errs:
        print("VALIDATION FAILED:")
        for e in errs:
            print(f"  - {e}")
        sys.exit(1)

    print("VALIDATION PASSED")