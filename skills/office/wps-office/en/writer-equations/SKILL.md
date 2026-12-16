---
name: wps-office-writer-equations
title: "Equation structures and LaTeX input"
description: "Build nested expressions and distinguish current and legacy editors."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Writer", "LaTeX", "Numerator", "Denominator", "Fraction"]
sources:
  - title: "Guide to Inserting Equations in WPS Docs for Mac"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2103063660796170241-guide-to-inserting-equations-in-wps-docs-for-mac"
  - title: "WPS Docs Insert Formula Feature Guide"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2104742024711884802-wps-docs-insert-formula-feature-guide"
  - title: "How can we use equation editor in WPS Writer"
    url: "https://www.wps.com/academy/how-can-we-use-equation-editor-in-wps-writer-quick-tutorials-1861509/"
---

# Equation structures and LaTeX input

In Writer on Mac open `Insert > Equation > Insert Equation` (Windows `Insert > Formula > Insert Formula` in current Help). Earlier ribbons offer `Insert > Equation > Equation Editor`.

1. Choose a fraction structure, click its numerator slot and insert a radical inside that slot. Click the denominator separately before typing.

2. For linear input choose **Insert LaTeX** from the same menu. Enter `\frac{\sqrt{x+1}}{n}`. Braces delimit the entire radicand and denominator.

![Numerator · Denominator · Fraction](./assets/writer-equations.svg)

3. WPS documents Windows LaTeX input from 12.1.0.20754. On a build without that item use the structure templates.

4. Click outside to finish, then select the expression to change its own size or symbols. A pasted screenshot has no editable slots.
