#!/usr/bin/env python3

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "CITATION.cff",
    "report/10T_Full_Adder_Project_Report.pdf",
    "schematics/base_10T_full_adder.png",
    "schematics/implemented_10T_full_adder.png",
    "simulations/base_10T_full_adder_waveform.png",
    "simulations/implemented_10T_full_adder_waveform.png",
    "results/base_paper_power.png",
    "results/final_optimized_power.png",
    "results/summary.csv",
]


def fail(errors, message):
    errors.append(message)


def validate_required_files(errors):
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            fail(errors, f"Missing required file: {relative}")


def validate_images(errors):
    try:
        from PIL import Image
    except ImportError:
        fail(errors, "Pillow is not installed")
        return

    for relative in REQUIRED_FILES:
        if not relative.lower().endswith(".png"):
            continue
        path = ROOT / relative
        if not path.is_file():
            continue
        try:
            with Image.open(path) as image:
                image.verify()
                with Image.open(path) as readable:
                    if readable.width < 100 or readable.height < 100:
                        fail(errors, f"Suspiciously small image: {relative}")
        except Exception as exc:
            fail(errors, f"Invalid PNG {relative}: {exc}")


def validate_summary(errors):
    path = ROOT / "results" / "summary.csv"
    if not path.is_file():
        return

    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        expected = [
            "scenario",
            "vdd_v",
            "process_corner",
            "length_nm",
            "average_current_ua",
            "average_power_uw",
            "source",
            "status",
        ]
        if reader.fieldnames != expected:
            fail(errors, "results/summary.csv has unexpected columns")
            return
        rows = list(reader)

    scenarios = {row["scenario"]: row for row in rows}
    if "base" not in scenarios or "combined" not in scenarios:
        fail(errors, "summary.csv must contain base and combined scenarios")
        return

    base = scenarios["base"]
    combined = scenarios["combined"]
    try:
        base_power = float(base["average_power_uw"])
        optimized_power = float(combined["average_power_uw"])
        reduction = (base_power - optimized_power) / base_power * 100
        if abs(reduction - 76.0) > 0.2:
            fail(errors, f"Unexpected reported reduction: {reduction:.2f}%")
        if abs(base_power - 29.58) > 0.001:
            fail(errors, "Base power must be 29.58 uW")
        if abs(optimized_power - 7.099) > 0.001:
            fail(errors, "Combined power must be 7.099 uW")
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        fail(errors, f"Invalid power summary values: {exc}")


def validate_truth_table(errors):
    readme = ROOT / "README.md"
    if not readme.is_file():
        return
    text = readme.read_text(encoding="utf-8")
    combinations = [
        "| 0 | 0 | 0 | 0 | 0 |",
        "| 0 | 0 | 1 | 1 | 0 |",
        "| 0 | 1 | 0 | 1 | 0 |",
        "| 0 | 1 | 1 | 0 | 1 |",
        "| 1 | 0 | 0 | 1 | 0 |",
        "| 1 | 0 | 1 | 0 | 1 |",
        "| 1 | 1 | 0 | 0 | 1 |",
        "| 1 | 1 | 1 | 1 | 1 |",
    ]
    missing = [row for row in combinations if row not in text]
    if missing:
        fail(errors, "README truth table is missing one or more combinations")


def validate_local_links(errors):
    for markdown in ROOT.rglob("*.md"):
        if ".git" in markdown.parts:
            continue
        text = markdown.read_text(encoding="utf-8")
        for match in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", text):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = target.split("#", 1)[0].split("?", 1)[0]
            if not target:
                continue
            resolved = (markdown.parent / target).resolve()
            if not resolved.exists():
                fail(errors, f"Broken local link in {markdown.relative_to(ROOT)}: {target}")


def main():
    errors = []
    validate_required_files(errors)
    validate_images(errors)
    validate_summary(errors)
    validate_truth_table(errors)
    validate_local_links(errors)

    if errors:
        print("Repository validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Repository validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
