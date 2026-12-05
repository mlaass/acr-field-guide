# ACR field guide: the 50 WCAG 2.1 A/AA rows, and which ones a tool can actually decide

An Accessibility Conformance Report (ACR) in the VPAT® 2.5 WCAG layout has one row for each of the 50 WCAG 2.1
Level A and AA success criteria. Every row needs one of four terms: **Supports**, **Partially Supports**,
**Does Not Support** or **Not Applicable**. "Not Evaluated" is only allowed in the AAA table
([Section508.gov](https://www.section508.gov/sell/how-to-create-acr-with-vpat/)).

Automated checkers such as axe-core, WAVE and Lighthouse are good at finding failures. They can almost never prove
that a criterion is met. This guide sorts the 50 rows into four groups so you know where a scan is evidence and where
someone has to sit down with a keyboard, a zoomed browser and a screen reader:

| Group | Rows | What it means for the ACR |
|---|---|---|
| **Tool finds failures** | 9 | A scan can fill "Does Not Support" or "Partially Supports" with evidence. A clean result still needs a quick human look (is the alt text meaningful?). |
| **Script flags, person confirms** | 10 | A scripted check (tab-through, 320 px viewport, 200 % zoom, spacing override) points at likely problems. A person decides. |
| **Person only** | 30 | No tool can decide these. Mark them from manual testing, or leave them open in a draft. |
| **See note** | 1 | 4.1.1 Parsing, covered by W3C's 2023 errata. |

So a scan alone can't fill an ACR. It is a good first pass for 9 rows, a pointer for 10 more, and silent on 30.

`criteria.csv` holds the same data in machine-readable form (`id, name, level, testability, tool_can_catch,
person_must_check`) if you want to seed your own report template or test plan with it.

## The 50 rows
