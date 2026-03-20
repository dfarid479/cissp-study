#!/usr/bin/env python3
"""
CISSP Domain Quiz
Usage: python3 quiz.py [1-8]
       python3 quiz.py          (interactive domain selection)
"""

import json
import os
import random
import re
import sys
import textwrap
import datetime

# ── Paths ──────────────────────────────────────────────────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
QUESTIONS_DIR = os.path.join(SCRIPT_DIR, "questions")
TRACKER_PATH = os.path.join(SCRIPT_DIR, "progress-tracker.md")

# ── Domain metadata ─────────────────────────────────────────────────────────
DOMAINS = {
    1: ("Security and Risk Management", "16%"),
    2: ("Asset Security", "10%"),
    3: ("Security Architecture and Engineering", "13%"),
    4: ("Communication and Network Security", "13%"),
    5: ("Identity and Access Management", "13%"),
    6: ("Security Assessment and Testing", "12%"),
    7: ("Security Operations", "13%"),
    8: ("Software Development Security", "10%"),
}

PASS_THRESHOLD = 0.70  # 70%
QUIZ_SIZE = 20

WIDTH = 72


# ── Helpers ─────────────────────────────────────────────────────────────────

def hr(char="─"):
    return char * WIDTH


def wrap(text, indent="  "):
    return textwrap.fill(text, width=WIDTH, subsequent_indent=indent)


# ── Core quiz logic ─────────────────────────────────────────────────────────

def load_questions(domain_num: int):
    path = os.path.join(QUESTIONS_DIR, f"domain{domain_num}.json")
    if not os.path.exists(path):
        print(f"\n[ERROR] Question file not found: {path}")
        sys.exit(1)
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    qs = data.get("questions", [])
    if len(qs) < QUIZ_SIZE:
        print(f"\n[ERROR] domain{domain_num}.json has fewer than {QUIZ_SIZE} questions ({len(qs)} found).")
        sys.exit(1)
    return qs, data.get("name", DOMAINS[domain_num][0])


def select_questions(questions):
    return random.sample(questions, QUIZ_SIZE)


def display_question(num: int, total: int, q: dict):
    print(f"\n{hr()}")
    print(f"  Question {num} of {total}")
    print(hr())
    print(wrap(q["question"]))
    print()
    for letter in ("A", "B", "C", "D"):
        choice_text = textwrap.fill(
            f"  {letter}) {q['choices'][letter]}",
            width=WIDTH,
            subsequent_indent="     "
        )
        print(choice_text)
    print()


def get_answer() -> str:
    while True:
        raw = input("  Your answer (A/B/C/D) or Q to quit: ").strip().upper()
        if raw in ("A", "B", "C", "D"):
            return raw
        if raw == "Q":
            print("\n  Quiz aborted.\n")
            sys.exit(0)
        print("  Invalid — enter A, B, C, or D (or Q to quit).")


def run_quiz(domain_num: int):
    questions, name = load_questions(domain_num)
    selected = select_questions(questions)
    total = len(selected)
    score = 0
    missed = []

    print(f"\n{'=' * WIDTH}")
    print(f"  CISSP — Domain {domain_num}: {name}")
    print(f"  {total} questions  |  Pass threshold: {int(PASS_THRESHOLD * 100)}%  ({int(total * PASS_THRESHOLD)} correct needed)")
    print(f"{'=' * WIDTH}")
    input("  Press Enter to begin...")

    for i, q in enumerate(selected, start=1):
        display_question(i, total, q)
        answer = get_answer()
        correct = q["answer"]

        if answer == correct:
            score += 1
            print(f"\n  ✓ CORRECT — The answer is {correct}.")
        else:
            missed.append((i, q, answer))
            print(f"\n  ✗ INCORRECT — You chose {answer}. Correct answer: {correct}.")

        exp = wrap(q["explanation"], indent="    ")
        print(f"\n  Explanation: {exp[2:]}\n")  # strip the leading "  " from wrap

        running_pct = score / i * 100
        print(f"  Running score: {score}/{i}  ({running_pct:.0f}%)")

    return score, total, missed


def display_summary(domain_num: int, score: int, total: int, missed: list) -> bool:
    pct = score / total * 100
    passed = pct >= PASS_THRESHOLD * 100
    result_label = "✓ PASS" if passed else "✗ FAIL"

    print(f"\n{'=' * WIDTH}")
    print(f"  FINAL SCORE — Domain {domain_num}: {DOMAINS[domain_num][0]}")
    print(f"{'=' * WIDTH}")
    print(f"  Score:   {score} / {total}  ({pct:.1f}%)")
    print(f"  Result:  {result_label}  (threshold: {int(PASS_THRESHOLD * 100)}%)")

    if missed:
        nums = ", ".join(str(n) for n, _, _ in missed)
        print(f"\n  Missed questions: {nums}")
        print()
        show = input("  Review missed questions? (y/n): ").strip().lower()
        if show == "y":
            for num, q, chosen in missed:
                print(f"\n  {hr('-')}")
                print(f"  Q{num}: {wrap(q['question'])}")
                print(f"  You chose:  {chosen}) {q['choices'][chosen]}")
                print(f"  Correct:    {q['answer']}) {q['choices'][q['answer']]}")
                print(f"  {wrap(q['explanation'])}")

    print(f"\n{'=' * WIDTH}\n")
    return passed


# ── Progress tracker update ──────────────────────────────────────────────────

def update_progress_tracker(domain_num: int, score: int, total: int) -> bool:
    if not os.path.exists(TRACKER_PATH):
        print(f"  [WARN] progress-tracker.md not found at {TRACKER_PATH}")
        return False

    today = datetime.date.today().strftime("%Y-%m-%d")
    pct = int(score / total * 100)
    score_str = f"{score}/{total} ({pct}%)"

    if pct >= 80:
        status = "🟢 Confident"
    elif pct >= 70:
        status = "🟡 In Progress"
    else:
        status = "🟠 Review Needed"

    with open(TRACKER_PATH, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # ── 1. Update the dashboard summary row ───────────────────────────────
    # Dashboard rows look like: | D1 – Security... | 16% | `1` | — | —/— | 🔴 Not Started |
    # En-dash \u2013 separates "D1" from domain name in the table
    dashboard_re = re.compile(rf"^\|\s*D{domain_num}\s*\u2013")
    updated_dashboard = False

    for i, line in enumerate(lines):
        if dashboard_re.match(line):
            parts = line.split("|")
            # parts layout: ['', ' D1 – ... ', ' 16% ', ' `1` ', ' Last Reviewed ', ' Practice Q ', ' Status ', '']
            if len(parts) >= 7:
                parts[4] = f" {today} "
                parts[5] = f" {score_str} "
                parts[6] = f" {status} "
                lines[i] = "|".join(parts)
                updated_dashboard = True
            break

    if not updated_dashboard:
        print(f"  [WARN] Could not locate Domain {domain_num} row in dashboard table.")

    # ── 2. Append to the domain's Flashcard Score Log ─────────────────────
    # Section header: ## Domain N — Name  (em-dash \u2014)
    # Within section, find "### Flashcard Score Log" then the placeholder or last data row
    domain_section_re = re.compile(rf"^## Domain {domain_num}\s*\u2014")
    flashcard_header_re = re.compile(r"^### Flashcard Score Log")
    placeholder_re = re.compile(r"^\|\s*\u2014\s*\|\s*\u2014\s*\|\s*\u2014\s*\|")
    new_row = f"| {today} | {score_str} | Domain {domain_num} quiz |\n"

    in_domain = False
    in_log = False
    inserted = False

    for i, line in enumerate(lines):
        if not in_domain and domain_section_re.match(line):
            in_domain = True
            continue
        if in_domain and not in_log and flashcard_header_re.match(line):
            in_log = True
            continue
        if in_domain and in_log and not inserted:
            if placeholder_re.match(line):
                lines[i] = new_row
                inserted = True
                break
            # If no placeholder (second+ run), insert before the next separator or heading
            if line.startswith("---") or (line.startswith("## ") and "Domain" in line):
                lines.insert(i, new_row)
                inserted = True
                break

    if not inserted:
        print(f"  [WARN] Could not locate Flashcard Score Log for Domain {domain_num}.")

    with open(TRACKER_PATH, "w", encoding="utf-8") as f:
        f.writelines(lines)

    return updated_dashboard or inserted


# ── Interactive domain selection ─────────────────────────────────────────────

def select_domain_interactively() -> int:
    print(f"\n{'=' * WIDTH}")
    print("  CISSP Domain Quiz — Select a Domain")
    print(f"{'=' * WIDTH}")
    for n, (name, weight) in DOMAINS.items():
        print(f"  {n}. Domain {n}: {name} ({weight})")
    print()
    while True:
        raw = input("  Enter domain number (1-8): ").strip()
        if raw.isdigit() and 1 <= int(raw) <= 8:
            return int(raw)
        print("  Invalid — enter a number from 1 to 8.")


# ── Entry point ──────────────────────────────────────────────────────────────

def main():
    if len(sys.argv) == 2:
        arg = sys.argv[1]
        if not arg.isdigit() or not (1 <= int(arg) <= 8):
            print("Usage: python3 quiz.py [1-8]")
            sys.exit(1)
        domain_num = int(arg)
    elif len(sys.argv) == 1:
        domain_num = select_domain_interactively()
    else:
        print("Usage: python3 quiz.py [1-8]")
        sys.exit(1)

    score, total, missed = run_quiz(domain_num)
    display_summary(domain_num, score, total, missed)

    choice = input("  Log this score to progress-tracker.md? (y/n): ").strip().lower()
    if choice == "y":
        success = update_progress_tracker(domain_num, score, total)
        if success:
            print("  Score logged to progress-tracker.md.\n")
        else:
            print("  [ERROR] Could not update progress-tracker.md.\n")
    else:
        print("  Score not logged.\n")


if __name__ == "__main__":
    main()
