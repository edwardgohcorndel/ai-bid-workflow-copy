#!/usr/bin/env python3
"""
Mechanical first-pass checks for a tender response.

Catches the deterministic defects fast (placeholders, spacing/hyphenation slips,
doubled words, redundancy, mixed number styles) so the reviewer can focus reading
time on grammar, garbled text and cross-question consistency.

Usage:
    python mechanical_checks.py <file.txt>          # plain text (extract .docx/pdf first)
    python mechanical_checks.py <file.txt> --from "Question 1"   # ignore everything before the marker

This is a FIRST PASS only. It does NOT replace reading every answer in full for
grammar, merged/garbled sentences, broken quotes and internal consistency.
"""
import re, sys, argparse

PLACEHOLDERS = [
    r"\bXXXX+\b", r"\bXX\b", r"\[X\]", r"\[X\]%", r"\bFigure X\b", r"\bTBC\b",
    r"\bTBD\b", r"\[INSERT[^\]]*\]", r"\binsert\b", r"-\s*link\b", r"\bplaceholder\b",
    r"£X+", r"£X,XXX", r"\bYYYY\b", r"\bNN\b",
]

def scan(text):
    findings = {}

    # A. Placeholders
    ph = []
    for pat in PLACEHOLDERS:
        for m in re.finditer(pat, text, re.I):
            ctx = text[max(0, m.start()-40):m.end()+40].replace("\n", " ")
            ph.append(f"…{ctx.strip()}…")
    if ph:
        findings["PLACEHOLDERS (critical — remove before submission)"] = sorted(set(ph))

    # B. Spacing / punctuation slips
    sp = []
    for label, pat in [
        ("space before comma/full stop", r"\s+[,.](?:\s|$)"),
        ("missing space after '&'", r"&[A-Za-z]"),
        ("space inside '% '", r"\d\s+%"),
        ("space before hyphen in compound", r"\b[A-Za-z]+\s-[A-Za-z]+"),
        ("double space", r"[^\n] {2,}[^\n]"),
    ]:
        hits = [m.group(0).strip() for m in re.finditer(pat, text)]
        hits = [h for h in hits if h]
        if hits:
            sp.append(f"{label}: " + "; ".join(sorted(set(hits))[:8]))
    if sp:
        findings["SPACING / PUNCTUATION"] = sp

    # C. Doubled words ("the the")
    dbl = sorted(set(m.group(0) for m in re.finditer(r"\b(\w+)\s+\1\b", text, re.I)
                     if m.group(1).lower() not in {"had","that","very","sic"}))
    if dbl:
        findings["DOUBLED WORDS"] = dbl

    # D. Redundancy patterns
    red = []
    for label, pat in [("'over N+' redundant", r"\bover\s+[\d,]+\+"),
                       ("stacked hedges", r"\b(generally|typically|usually|often)\b[^.]{0,40}\b(generally|typically|usually|often)\b")]:
        if re.search(pat, text, re.I):
            red.append(label)
    if red:
        findings["REDUNDANCY"] = red

    # E. Mixed number style (spelled vs numeral) for common bid terms
    mixed = []
    for word, num in [("two","2"),("five","5"),("six","6"),("three","3"),("ten","10")]:
        if re.search(rf"\b{word}\b", text, re.I) and re.search(rf"\b{num}\b", text):
            # only interesting near the same noun
            nouns = ["working day","case stud","month","week","site","stage","KPI"]
            for n in nouns:
                if re.search(rf"\b{word}\b\s+{n}", text, re.I) and re.search(rf"\b{num}\b[\s-]?{n}", text, re.I):
                    mixed.append(f"'{word} {n}…' vs '{num} {n}…' — pick one style")
    for label, pats in [("'6.4pp' figure format", [r"6\.4pp", r"6\.4\s+pp", r"6\.4\s+percentage"]),
                        ("'1000' vs '1,000'", [r"\b1000\b", r"\b1,000\b"])]:
        present = [p for p in pats if re.search(p, text)]
        if len(present) > 1:
            mixed.append(f"{label}: multiple formats present")
    if mixed:
        findings["MIXED NUMBER STYLE (consistency)"] = sorted(set(mixed))

    return findings

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--from", dest="marker", default=None,
                    help="Ignore everything before the first occurrence of this marker")
    args = ap.parse_args()
    text = open(args.file, encoding="utf-8", errors="replace").read()
    if args.marker:
        i = text.find(args.marker)
        if i >= 0:
            text = text[i:]
        else:
            print(f"[warn] marker {args.marker!r} not found — scanning whole file\n")

    findings = scan(text)
    if not findings:
        print("No mechanical defects detected by first-pass scan.")
    else:
        for section, items in findings.items():
            print(f"\n=== {section} ===")
            for it in items:
                print(f"  • {it}")
    print("\n[reminder] This is a first pass only. Now read every answer in full for "
          "grammar, garbled/merged text, broken quotes, and cross-question consistency.")

if __name__ == "__main__":
    main()
