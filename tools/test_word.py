# Copyright 2026 Keith Crawford. Licensed under the Apache License, Version 2.0.
"""Planted-fault tests for tools/make-word --check.

Usage: python tools/test_word.py

Copies the kit to a temporary folder, plants one fault at a time, and confirms
the check notices. Needs the same packages as tools/make-word.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from docx import Document

ROOT = Path(__file__).resolve().parent.parent
POLICY, WORD = "kit/policy.md", "kit/word/ai-use-policy-level-1.docx"


def markdown_changed(repo):
    p = repo / POLICY
    p.write_text(p.read_text(encoding="utf-8").replace("30 days", "60 days", 1), encoding="utf-8", newline="\n")


def word_changed(repo):
    doc = Document(repo / WORD)
    doc.paragraphs[3].add_run(" Edited by hand.")
    doc.save(repo / WORD)


def word_missing(repo):
    (repo / WORD).unlink()


def word_without_source(repo):
    shutil.copyfile(repo / WORD, repo / "kit/word/another.docx")


def main():
    bad = 0
    for plant in (None, markdown_changed, word_changed, word_missing, word_without_source):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            shutil.copytree(ROOT / "kit", repo / "kit")
            (repo / "tools").mkdir()
            shutil.copyfile(ROOT / "tools/make-word", repo / "tools/make-word")
            if plant:
                plant(repo)
            p = subprocess.run([sys.executable, str(repo / "tools/make-word"), "--check"], capture_output=True, text=True)
            right = (p.returncode == 0) if not plant else (p.returncode == 1 and "E-WORD" in p.stdout)
            print(("ok   " if right else "FAIL ") + (plant.__name__ if plant else "unchanged kit passes"))
            if not right:
                bad += 1
                print(p.stdout + p.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
