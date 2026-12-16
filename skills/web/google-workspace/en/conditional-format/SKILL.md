---
name: gws-conditional-format
title: "Custom formulas for whole-row formatting"
description: "Anchor the status column, shift the row reference and resolve competing rules."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "Conditional formatting", "Custom formulas"]
sources:
  - title: "Use conditional formatting rules in Google Sheets"
    url: "https://support.google.com/docs/answer/78413?hl=en"
---

# Custom formulas for whole-row formatting

**Sheets → select A2:F100 → Format → Conditional formatting**

- Choose **Single color**. Check **Apply to range** starts at A2 so row 1 headings remain untouched.

- Under **Format cells if** select **Custom formula is**. Enter `=$C2="Done"`, choose a fill under **Formatting style**, then **Done**.

- The rule is written for the top-left cell. `$C` holds column C across A:F, while `2` changes to 3, 4 and onward down the range.

![Row / Test / C / Fill · 2 / $C2 / Done / A2:F2 · 3 / $C3 / Open / — · 4 / $C4 / Done / A4:F4](./assets/diagram.svg)

- `=$C$2="Done"` makes every row follow C2. If the range begins at row 5, use `=$C5="Done"` instead.

- For an additional nonblank test use `=AND($A2<>"",$C2="Done")`. For another sheet use `INDIRECT` inside a custom rule.

- Drag rules in the sidebar to reorder them. Sheets uses the first true rule, so put narrower exceptions above broad tests.
