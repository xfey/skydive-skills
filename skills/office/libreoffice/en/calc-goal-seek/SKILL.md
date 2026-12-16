---
name: libreoffice-calc-goal-seek
title: "Goal Seek with one variable"
description: "Solve backward from a desired result to one input cell."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Goal Seek", "Target Value", "Variable Cell"]
sources:
  - title: "Applying Goal Seek"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/goalseek.html"
  - title: "Goal Seek"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/01/06040000.html"
---

# Goal Seek with one variable

Select a calculated cell and choose `Tools > Goal Seek`. Its formula must depend on the input being adjusted.

1. **Formula cell** holds the expression. For `=A2*B2` in C2, specify C2 here.

2. Enter the desired numeric result in **Target value** and a single editable input such as A2 in **Variable cell**.

![Target · Formula · Variable](./assets/calc-goal-seek.svg)

3. Start the search. Other inputs stay fixed. A zero multiplier or a flat formula can make the target unreachable.

4. Accept the candidate to write it into the variable cell or decline to retain the original. For multiple roots, another starting value may produce a different result.
