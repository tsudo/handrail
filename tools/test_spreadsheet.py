# Copyright 2026 Keith Crawford. Licensed under the Apache License, Version 2.0.
"""Calculate the inventory spreadsheets on awkward rows and compare the tiers.

Usage: python tools/test_spreadsheet.py

Fills copies of the three inventories, has LibreOffice calculate them, and reads
the results. Needs openpyxl and LibreOffice (soffice). Runs on GitHub.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
FILES = [("kit/inventory.xlsx", "Inventory"), ("kit/ai-register.xlsx", "Inventory (Level 1)"),
         ("examples/consulting-practice/inventory.xlsx", "Inventory")]
N, LOW = "Not needed", ["Low"] * 7
# Columns F to Q: seven ratings, autonomy, reversibility, outside content, disclosure, trifecta.
CASES = [
    ("one Low, the rest blank", ["Low"], "Incomplete", "Yes"),
    ("every follow-up blank", LOW, "Incomplete", "Yes"),
    ("complete and Low", LOW + [N, N, N, N], "Low", "No"),
    ("an unknown Medium", ["Medium (u)"] + LOW[1:] + [N, N, N, N], "Medium", "Yes"),
    ("misspelled Severe", ["Low", "Low", "Sever"] + LOW[3:] + [N, N, N, N], "Check ratings", "Yes"),
    ("Not needed on a main question", [N] + LOW[1:] + [N, N, N, N], "Check ratings", "Yes"),
    ("one Severe, the rest blank", ["Severe"], "Severe", "Yes"),
    ("Severe and a misspelling", ["Severe", "Lwo"] + LOW[2:] + [N, N, N, N, "No"], "Severe", "Yes"),
    ("Severe and complete", ["Severe"] + LOW[1:] + [N, N, "Low", N, "No"], "Severe", "No"),
    ("sensitivity High, trifecta blank", ["High"] + LOW[1:] + [N, N, "High", N], "Incomplete", "Yes"),
    ("sensitivity High, outside content not needed", ["High"] + LOW[1:] + [N, N, N, N, "No"], "Incomplete", "Yes"),
    ("sensitivity High, complete", ["High"] + LOW[1:] + [N, N, "Low", N, "No"], "High", "No"),
    ("trifecta applies", ["High"] + LOW[1:] + [N, N, "High", N, "Applies"], "Severe", "No"),
    ("trifecta applies, unconfirmed", ["High"] + LOW[1:] + [N, N, "High", N, "Applies (u)"], "Severe", "Yes"),
    ("trifecta broken, unconfirmed", ["High"] + LOW[1:] + [N, N, "High", N, "Broken (u)"], "Severe", "Yes"),
    ("trifecta broken", ["High"] + LOW[1:] + [N, N, "High", N, "Broken"], "High", "No"),
    ("trifecta misspelled", ["High"] + LOW[1:] + [N, N, "High", N, "Aplies"], "Check ratings", "Yes"),
    ("audience High, disclosure not needed", ["Low"] * 3 + ["High"] + ["Low"] * 3 + [N, N, "Low", N, "No"], "Incomplete", "Yes"),
    ("audience High, complete", ["Low"] * 3 + ["High"] + ["Low"] * 3 + [N, N, "Low", "Low", "No"], "High", "No"),
    ("can act, autonomy not needed", LOW[:6] + ["High", N, "Low", N, N], "Incomplete", "Yes"),
    ("can act, complete", LOW[:6] + ["High", "Medium", "Low", N, N], "High", "No"),
    ("disclosure High", LOW + [N, N, N, "High"], "High", "No"),
]
EXAMPLE = {3: ("Severe", "No"), 4: ("High", "No"), 5: ("High", "No"), 6: ("Severe", "Yes"), 7: ("High", "No")}
FIRST = 20


def main():
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for i, (rel, sheet) in enumerate(FILES):
            book = openpyxl.load_workbook(ROOT / rel)
            for r, (_, values, _, _) in enumerate(CASES, FIRST):
                for c, v in enumerate(values, 6):
                    book[sheet].cell(r, c, v)
            book[sheet]["B100"] = "A tool with a name and no ratings"
            book.save(tmp / f"{i}.xlsx")
        subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", str(tmp / "out"),
                        *(str(tmp / f"{i}.xlsx") for i in range(len(FILES)))], check=True, capture_output=True, timeout=300)
        for i, (rel, sheet) in enumerate(FILES):
            page = openpyxl.load_workbook(tmp / "out" / f"{i}.xlsx", data_only=True)[sheet]
            wanted = [(name, r, tier, prov) for r, (name, _, tier, prov) in enumerate(CASES, FIRST)]
            wanted += [("named only", 100, "Incomplete", "Yes"), ("empty row", 101, "", "")]
            if rel.startswith("examples/"):
                wanted += [(f"example row {r}", r, *want) for r, want in EXAMPLE.items()]
            right = 0
            for name, r, tier, prov in wanted:
                got = (page.cell(r, 18).value or "", page.cell(r, 19).value or "")
                if got == (tier, prov):
                    right += 1
                else:
                    bad += 1
                    print(f"FAIL {rel}: {name}: got {got}, wanted {(tier, prov)}")
            print(f"{rel}: {right} of {len(wanted)} right")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
