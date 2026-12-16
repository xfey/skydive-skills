---
name: powerpoint-equation-input
title: "Equation structures, linear input and LaTeX conversion"
description: "Build editable equations with structure slots and convert supported linear syntax to stacked notation."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Equation, LaTeX, UnicodeMath, Professional, Fraction]
sources:
  - title: "Write an equation or formula | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/training/write-an-equation-or-formula"
  - title: "Linear format equations using UnicodeMath and LaTeX in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/linear-format-equations-using-unicodemath-and-latex-in-word"
  - title: "Use keyboard shortcuts to create PowerPoint presentations | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/powerpoint/use-keyboard-shortcuts-to-create-powerpoint-presentations"
---

# Equation structures, linear input and LaTeX conversion

Use `Insert > Equation > Insert New Equation` (Windows Alt+=). Click inside the math region to reveal **Equation** tools. An ordinary text box treats commands as literal text.

1. Under **Structures**, insert **Fraction** or **Script**. Click each dotted slot or use arrow keys to leave a nested exponent before typing the next operator.

2. In UnicodeMath linear input, type `(a+b)/c` and press Space to build a fraction where automatic conversion is active. Use `x^2` for an exponent and `x_i` for a subscript.

![Linear (UnicodeMath) · Fraction (Slots) · Professional (Stacked)](./assets/equation-input.svg)

3. For LaTeX source, use Microsoft 365 Word. In an equation select `Equation > Conversions > LaTeX`, enter `\frac{a+b}{c}` without dollar signs and choose **Convert > Professional**.

4. Copy the formatted equation and paste into PowerPoint with ⌘V (Windows Ctrl+V). Keep it as an Office equation for editing. PowerPoint’s documented linear input is UnicodeMath, so use **Fraction** for a native fallback.
