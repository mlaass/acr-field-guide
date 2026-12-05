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

### Tool finds failures (9 criteria: 7 A, 2 AA)

| SC | Criterion | What a tool can catch | What a person must check |
|---|---|---|---|
| 1.1.1 | [Non-text Content](https://www.w3.org/WAI/WCAG21/Understanding/non-text-content.html) | images, image buttons, inputs and SVGs with no text alternative | the alt text actually describes the image; decorative images are hidden from screen readers |
| 1.3.1 | [Info and Relationships](https://www.w3.org/WAI/WCAG21/Understanding/info-and-relationships.html) | form fields without labels, data tables without headers, broken list markup | headings, groups, required-field markers and table structure in the code match what the screen shows |
| 2.4.1 | [Bypass Blocks](https://www.w3.org/WAI/WCAG21/Understanding/bypass-blocks.html) | pages with no skip link, landmarks or headings to jump past repeated navigation | the skip link works and lands focus on the main content |
| 2.4.2 | [Page Titled](https://www.w3.org/WAI/WCAG21/Understanding/page-titled.html) | missing or empty page titles | each title says which page and product the user is on |
| 3.1.1 | [Language of Page](https://www.w3.org/WAI/WCAG21/Understanding/language-of-page.html) | missing or invalid lang attribute on the page | the declared language is the page's main language |
| 3.3.2 | [Labels or Instructions](https://www.w3.org/WAI/WCAG21/Understanding/labels-or-instructions.html) | fields with no label at all | formats, required fields and constraints are explained before the user submits |
| 4.1.2 | [Name, Role, Value](https://www.w3.org/WAI/WCAG21/Understanding/name-role-value.html) | buttons, fields and ARIA widgets without a name or with an invalid role or state | custom widgets (menus, tabs, toggles, comboboxes) announce their name, role and current state in a screen reader |
| 1.3.5 | [Identify Input Purpose](https://www.w3.org/WAI/WCAG21/Understanding/identify-input-purpose.html) | invalid autocomplete values | fields that ask about the user (name, email, address, phone) have the right autocomplete value |
| 1.4.3 | [Contrast (Minimum)](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html) | text below 4.5:1 (3:1 for large text) against a solid background | text over images, gradients and in states such as hover and disabled |

### Script flags, person confirms (10 criteria: 4 A, 6 AA)

| SC | Criterion | What a tool can catch | What a person must check |
|---|---|---|---|
| 2.1.1 | [Keyboard](https://www.w3.org/WAI/WCAG21/Understanding/keyboard.html) | click handlers on elements that cannot take keyboard focus | every task in the product can be done with Tab, Enter, Space and arrow keys alone |
| 2.1.2 | [No Keyboard Trap](https://www.w3.org/WAI/WCAG21/Understanding/no-keyboard-trap.html) | focus that never leaves a widget during a scripted tab-through | no dialog, editor or embed holds keyboard focus with no way out |
| 2.4.4 | [Link Purpose (In Context)](https://www.w3.org/WAI/WCAG21/Understanding/link-purpose-in-context.html) | links named only "click here", "read more" or a bare URL | each link's purpose is clear from its text or its sentence |
| 2.5.3 | [Label in Name](https://www.w3.org/WAI/WCAG21/Understanding/label-in-name.html) | accessible names that do not contain the visible label text | voice-control users can activate controls by saying what they see |
| 1.3.4 | [Orientation](https://www.w3.org/WAI/WCAG21/Understanding/orientation.html) | CSS or script that locks the page to portrait or landscape | the product works in both orientations on a phone or tablet |
| 1.4.4 | [Resize Text](https://www.w3.org/WAI/WCAG21/Understanding/resize-text.html) | content cut off or overlapping at 200 % zoom (scripted proxy) | at 200 % browser zoom nothing is lost and every task still works |
| 1.4.10 | [Reflow](https://www.w3.org/WAI/WCAG21/Understanding/reflow.html) | horizontal scrolling at a 320 CSS px wide viewport | content reads in one column at 320 px; only maps, tables and similar may scroll both ways |
| 1.4.12 | [Text Spacing](https://www.w3.org/WAI/WCAG21/Understanding/text-spacing.html) | clipped or overlapping text after a script applies the WCAG spacing values | with increased line, letter, word and paragraph spacing, nothing is cut off |
| 2.4.6 | [Headings and Labels](https://www.w3.org/WAI/WCAG21/Understanding/headings-and-labels.html) | skipped or empty headings, duplicate labels | headings and labels describe the section or field they belong to |
| 2.4.7 | [Focus Visible](https://www.w3.org/WAI/WCAG21/Understanding/focus-visible.html) | elements where a scripted tab-through shows no visible focus change | the focus indicator is visible on every interactive element in every state |

### Person only (30 criteria: 18 A, 12 AA)

| SC | Criterion | What a tool can catch | What a person must check |
|---|---|---|---|
| 1.2.1 | [Audio-only and Video-only (Prerecorded)](https://www.w3.org/WAI/WCAG21/Understanding/audio-only-and-video-only-prerecorded.html) | nothing reliable | a transcript for audio-only, a transcript or audio track for silent video; Not Applicable if there is none |
| 1.2.2 | [Captions (Prerecorded)](https://www.w3.org/WAI/WCAG21/Understanding/captions-prerecorded.html) | nothing reliable | captions exist on every prerecorded video with sound, and are accurate and in sync |
| 1.2.3 | [Audio Description or Media Alternative (Prerecorded)](https://www.w3.org/WAI/WCAG21/Understanding/audio-description-or-media-alternative-prerecorded.html) | nothing reliable | important visual-only information in videos is described or covered by a text alternative |
| 1.3.2 | [Meaningful Sequence](https://www.w3.org/WAI/WCAG21/Understanding/meaningful-sequence.html) | nothing reliable | the reading order a screen reader follows matches the visual order |
| 1.3.3 | [Sensory Characteristics](https://www.w3.org/WAI/WCAG21/Understanding/sensory-characteristics.html) | nothing reliable | instructions do not rely only on shape, position, size or sound ("click the green button on the right") |
| 1.4.1 | [Use of Color](https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html) | links in body text told apart only by colour (partly) | colour is never the only way to show state, errors, required fields or chart series |
| 1.4.2 | [Audio Control](https://www.w3.org/WAI/WCAG21/Understanding/audio-control.html) | nothing reliable | audio that plays automatically for more than 3 seconds can be paused or muted |
| 2.1.4 | [Character Key Shortcuts](https://www.w3.org/WAI/WCAG21/Understanding/character-key-shortcuts.html) | nothing reliable | single-key shortcuts can be turned off or remapped, or only work when the control has focus |
| 2.2.1 | [Timing Adjustable](https://www.w3.org/WAI/WCAG21/Understanding/timing-adjustable.html) | meta refresh redirects | session timeouts warn the user and let them extend the time |
| 2.2.2 | [Pause, Stop, Hide](https://www.w3.org/WAI/WCAG21/Understanding/pause-stop-hide.html) | blink and marquee elements | carousels, tickers and animations that run longer than 5 seconds can be paused |
| 2.3.1 | [Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html) | nothing reliable | nothing flashes more than three times per second |
| 2.4.3 | [Focus Order](https://www.w3.org/WAI/WCAG21/Understanding/focus-order.html) | nothing reliable | tabbing moves through the page in an order that keeps meaning, including in dialogs |
| 2.5.1 | [Pointer Gestures](https://www.w3.org/WAI/WCAG21/Understanding/pointer-gestures.html) | nothing reliable | anything that needs a swipe, pinch or path drag also works with a single tap or click |
| 2.5.2 | [Pointer Cancellation](https://www.w3.org/WAI/WCAG21/Understanding/pointer-cancellation.html) | nothing reliable | actions fire on release, not on press, or can be aborted |
| 2.5.4 | [Motion Actuation](https://www.w3.org/WAI/WCAG21/Understanding/motion-actuation.html) | nothing reliable | shake or tilt features also have an on-screen control and can be turned off |
| 3.2.1 | [On Focus](https://www.w3.org/WAI/WCAG21/Understanding/on-focus.html) | nothing reliable | moving focus onto a control never submits a form, opens a window or jumps the page |
| 3.2.2 | [On Input](https://www.w3.org/WAI/WCAG21/Understanding/on-input.html) | nothing reliable | changing a field or select does not trigger an unexpected change of context without warning |
| 3.3.1 | [Error Identification](https://www.w3.org/WAI/WCAG21/Understanding/error-identification.html) | nothing reliable | input errors are named in text and point to the field, not only shown by a red border |
| 1.2.4 | [Captions (Live)](https://www.w3.org/WAI/WCAG21/Understanding/captions-live.html) | nothing reliable | live video with audio (webinars, streams in the product) has captions |
| 1.2.5 | [Audio Description (Prerecorded)](https://www.w3.org/WAI/WCAG21/Understanding/audio-description-prerecorded.html) | nothing reliable | prerecorded video has audio description where visuals carry information |
| 1.4.5 | [Images of Text](https://www.w3.org/WAI/WCAG21/Understanding/images-of-text.html) | nothing reliable | text is real text, not pictures of text (logos excepted) |
| 1.4.11 | [Non-text Contrast](https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html) | nothing reliable | field borders, icons, focus rings and chart elements reach 3:1 against their background |
| 1.4.13 | [Content on Hover or Focus](https://www.w3.org/WAI/WCAG21/Understanding/content-on-hover-or-focus.html) | nothing reliable | tooltips and popovers can be dismissed with Esc, can be hovered, and stay until dismissed |
| 2.4.5 | [Multiple Ways](https://www.w3.org/WAI/WCAG21/Understanding/multiple-ways.html) | nothing reliable | there are at least two ways to reach each page (navigation, search, sitemap, links) |
| 3.1.2 | [Language of Parts](https://www.w3.org/WAI/WCAG21/Understanding/language-of-parts.html) | invalid lang values on elements | passages in another language carry their own lang attribute |
| 3.2.3 | [Consistent Navigation](https://www.w3.org/WAI/WCAG21/Understanding/consistent-navigation.html) | nothing reliable | repeated navigation appears in the same order on every screen |
| 3.2.4 | [Consistent Identification](https://www.w3.org/WAI/WCAG21/Understanding/consistent-identification.html) | nothing reliable | controls with the same function have the same name and icon everywhere |
| 3.3.3 | [Error Suggestion](https://www.w3.org/WAI/WCAG21/Understanding/error-suggestion.html) | nothing reliable | when the product knows how to fix an input error, it says so |
| 3.3.4 | [Error Prevention (Legal, Financial, Data)](https://www.w3.org/WAI/WCAG21/Understanding/error-prevention-legal-financial-data.html) | nothing reliable | submissions with legal or financial effect, or that delete data, can be reviewed, corrected or undone |
| 4.1.3 | [Status Messages](https://www.w3.org/WAI/WCAG21/Understanding/status-messages.html) | nothing reliable | messages such as "saved", "3 results" or "uploading" are announced by a screen reader without moving focus |

### See note (1 criteria: 1 A, 0 AA)

| SC | Criterion | What a tool can catch | What a person must check |
|---|---|---|---|
| 4.1.1 | [Parsing](https://www.w3.org/WAI/WCAG21/Understanding/parsing.html) | nothing reliable | W3C's 2023 errata say this criterion is always satisfied for HTML and XML content; most ACRs mark it Supports with that note |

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
