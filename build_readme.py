#!/usr/bin/env python3
"""Regenerate README.md from criteria.csv (the table) and intro.md (the text above it)."""
import csv
from pathlib import Path

HERE = Path(__file__).parent
LABEL = {
    "tool": "Tool finds failures",
    "script": "Script flags, person confirms",
    "person": "Person only",
    "note": "See note",
}


def slug(name: str) -> str:
    keep = "".join(c.lower() if c.isalnum() else "-" for c in name.replace("(", "").replace(")", "").replace(",", ""))
    return "-".join(p for p in keep.split("-") if p)


def table(rows):
    out = ["| SC | Criterion | What a tool can catch | What a person must check |", "|---|---|---|---|"]
    for r in rows:
        link = f"https://www.w3.org/WAI/WCAG21/Understanding/{slug(r['name'])}.html"
        catch = r["tool_can_catch"] or "nothing reliable"
        out.append(f"| {r['id']} | [{r['name']}]({link}) | {catch} | {r['person_must_check']} |")
    return "\n".join(out)


rows = list(csv.DictReader(open(HERE / "criteria.csv", newline="")))
parts = [(HERE / "intro.md").read_text().rstrip(), ""]
for key in ("tool", "script", "person", "note"):
    group = [r for r in rows if r["testability"] == key]
    a = sum(r["level"] == "A" for r in group)
    parts += [f"### {LABEL[key]} ({len(group)} criteria: {a} A, {len(group) - a} AA)", "", table(group), ""]
parts.append((HERE / "outro.md").read_text().rstrip())
(HERE / "README.md").write_text("\n".join(parts) + "\n")
print(f"README.md: {len(rows)} criteria")
