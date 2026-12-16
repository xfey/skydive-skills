---
name: word-equation-input
title: "UnicodeMath and LaTeX equation conversion"
description: "Switch linear input modes, group fractions and matrices, and convert Word equations to editable two-dimensional notation."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Equation", "UnicodeMath", "LaTeX", "Professional"]
sources:
  - title: "Linear format equations using UnicodeMath and LaTeX in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/linear-format-equations-using-unicodemath-and-latex-in-word"
  - title: "Keyboard shortcuts in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/word/keyboard-shortcuts-in-word"
---

# UnicodeMath and LaTeX equation conversion

The **Equation** tab interprets linear math inside an equation region. Grouping syntax depends on the selected input format.

1. Use `Insert > Equation` or `⌃=` on Mac (`Alt+=` on Windows). Click inside the math region and select **Unicode** or **LaTeX** in **Conversions** where available.

2. In UnicodeMath type `a/(b+c)` and press Space. Parentheses group the denominator. For a matrix use `\matrix(a&b@c&d)` with `&` between columns and `@` between rows.

![Two input formats, one built-up fraction](./assets/equation-input.svg)

3. In LaTeX mode enter `\frac{a}{b+c}` without dollar delimiters. Word accepts a subset of LaTeX commands. If a Mac build lacks the selector, use UnicodeMath or the Fraction gallery.

4. Choose `Convert > Professional` for a stacked fraction. **Linear** exposes editable input again. Apply conversion to the current equation unless the whole document should change.
