---
name: word-accessibility-checker
title: "Accessibility Checker, heading order and alternative text"
description: "Navigate reported issues and repair document structure, image descriptions and table header semantics."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Check Accessibility", "Alt Text", "Heading styles", "Table headers"]
sources:
  - title: "Make your Word documents accessible to people with disabilities | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/word/make-your-word-documents-accessible-to-people-with-disabilities"
  - title: "WebAIM: Microsoft Word - Creating Accessible Documents"
    url: "https://webaim.org/techniques/word/"
---

# Accessibility Checker, heading order and alternative text

The **Accessibility Checker** links findings to document objects. It can detect missing descriptions, while the author determines what information a graphic conveys.

1. Choose `Review > Check Accessibility`. Expand an error or warning and select an item to move to it. Inspect the explanation and recommended action in the pane.

2. Use built-in heading styles for section names. In `View > Navigation Pane` check for unintended jumps such as Heading 1 directly to Heading 3. Use descriptive hyperlink display text.

![Match each finding to the editable object](./assets/accessibility-checker.svg)

3. Open **View Alt Text** or **Edit Alt Text** on a graphic. Describe the conclusion or function. Mark purely ornamental objects **Decorative** so screen readers skip them.

4. For data tables identify the header row and use `Table Layout > Repeat Header Rows`. Split complex merged cells into a regular grid so each value has an unambiguous column heading.
