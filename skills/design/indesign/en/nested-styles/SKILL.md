---
name: indesign-nested-styles
title: "Nested styles, delimiters and composed lines"
description: "Sequence character styles by delimiter count or by the number of composed lines."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Nested Styles", "Nested Line Styles", "Drop Caps and Nested Styles"]
sources:
  - title: "Create nested styles"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/text-styles/created-nested-styles.html"
  - title: "End or remove a nested style"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/text-styles/end-or-remove-a-nested-style.html"
---

# Nested styles, delimiters and composed lines

Nested styles start at the beginning of each paragraph and advance in order. Line rules count visible lines again after reflow.

1. **Rule.** Open `Type > Paragraph Styles`, double-click a style and choose **Drop Caps and Nested Styles > New Nested Style**. Select a character style, count and delimiter.

2. **Through** 1 slash includes the first slash. **Up To** 1 slash stops immediately before it. A missing delimiter can extend the style to the end of the paragraph.

![Through 1 slash · Delimiter included · Up To 1 slash · Delimiter starts the next span](./assets/nested-styles.svg)

3. **Sequence.** Each rule begins where the previous rule stops. Use [None] to skip a span and [Repeat] to loop a specified number of preceding rules. Insert **End Nested Style Here** for an invisible boundary.

4. **Lines.** Under Nested Line Styles choose **New Line Style**, a character style and line count. If both rule types set the same attribute, the delimiter-based nested style wins.
