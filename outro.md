## A method that holds up

1. **Fix the scope.** Write down the product version and the screens you tested. Put both in the report.
2. **Scan every screen** with an automated tool and record failures per criterion.
3. **Do the manual passes:** keyboard only, 200 % zoom, 320 px width, screen reader on the two or three main tasks,
   captions on any video.
4. **Mark each row from evidence.** Failures anywhere → Partially Supports or Does Not Support, with the screen and the
   issue in the remark. Nothing found after both automated and manual checks → Supports. Content type absent → Not
   Applicable, with the reason.
5. **Describe the method** in the "Evaluation methods used" field: tools, versions, manual tests, assistive technology.
6. **Date it** and redo it on major releases. An ACR is a statement about one version.

A remark such as "The date picker on the booking screen can't be used with a keyboard; fix planned for release 4.2"
builds more trust with a buyer than a clean column of "Supports". Avoid "compliant", "certified" and "fully
accessible": there is no official certification, and an ACR can only say what was tested and what was found.

## Example

[A sample ACR draft](https://acrdraft.com/sample/acr.html?utm_source=github-own&utm_medium=content&utm_campaign=002-acr-draft)
for a made-up vendor site with deliberate faults shows the approach: every row names how it was tested, and the rows a
machine can't decide stay marked for manual review. A longer write-up of the conformance terms is in
[How to fill in an ACR honestly](https://acrdraft.com/guides/fill-in-an-acr-honestly.html?utm_source=github-own&utm_medium=content&utm_campaign=002-acr-draft).

## Sources

- W3C, [How to Meet WCAG 2.1 (quick reference)](https://www.w3.org/WAI/WCAG21/quickref/) and the Understanding pages linked in the tables.
- W3C, [WCAG 2.1 errata](https://www.w3.org/WAI/WCAG21/errata/) (4.1.1 Parsing).
- Section508.gov, [How to create an ACR with a VPAT®](https://www.section508.gov/sell/how-to-create-acr-with-vpat/).
- [axe-core rule descriptions](https://github.com/dequelabs/axe-core/blob/develop/doc/rule-descriptions.md) for what automated rules cover.

The split into groups is a practical judgement, not a W3C classification. Corrections are welcome as issues or pull requests.

## About

Maintained by the team behind [ACR Draft](https://acrdraft.com/?utm_source=github-own&utm_medium=content&utm_campaign=002-acr-draft),
a paid service of Top Focus LLC that writes draft ACRs from automated and scripted checks. This guide stands on its own
and is free to use under CC BY 4.0. Drafted with AI assistance and reviewed against the sources above.
It explains public standards in plain language and is not legal advice.

VPAT® is a registered service mark of the Information Technology Industry Council (ITI). This project is not
affiliated with ITI.
