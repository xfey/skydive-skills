---
name: indesign-span-split-columns
title: "Span and split columns within a text frame"
description: "Vary paragraph width and column count without breaking the story thread."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Span Columns", "Split Columns", "Gutter", "Text Frame Options"]
sources:
  - title: "Change text frame properties"
    url: "https://helpx.adobe.com/indesign/desktop/add-and-manage-text/add-and-manage-text-frames/change-text-frame-properties.html"
  - title: "Create and edit text styles"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/text-styles/create-and-edit-text-styles.html"
  - title: "Paragraph break options"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/composition-and-text-wrapping/paragraph-break-options-in-indesign.html"
---

# Span and split columns within a text frame

Frame columns establish the main measure. A paragraph can span several of those columns or subdivide just one.

1. **Frame.** Select the frame and press `⌘B` (`Ctrl+B`) for `Object > Text Frame Options`. Set Number and Gutter under Columns. For equal columns, width is (usable width − total gutters) ÷ count.

2. **Span.** Select the paragraph. From the `Type > Paragraph` panel menu open **Span Columns**. Choose Span Columns and enter a count or All. Text above the span balances across the affected columns.

![Span all · One paragraph crosses two columns · Split into two · Two subcolumns inside one column](./assets/span-split-columns.svg)

3. **Split.** Choose **Split Columns** and set Sub-columns, Inside Gutter and Outside Gutter. The inner gap separates subcolumns. The outer gap insets the block from its original column edges.

4. **Return.** Set the following paragraph to Single Column. Save the layout and space before/after in a paragraph style to repeat the transition as the story reflows.
