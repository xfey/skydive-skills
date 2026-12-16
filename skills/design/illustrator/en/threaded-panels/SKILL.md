---
name: illustrator-threaded-panels
title: "Flow package copy through columns and panels"
description: "Calculate the column width after insets, then thread excess copy into a second package panel."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Area Type, threaded text, columns, packaging]
sources:
  - title: "Add rows and columns to text"
    url: "https://helpx.adobe.com/illustrator/desktop/design-with-text/add-manage-text/add-rows-and-columns-to-text.html"
  - title: "Add margins to text and adjust the first baseline"
    url: "https://helpx.adobe.com/illustrator/desktop/design-with-text/add-manage-text/add-margins-to-text-and-adjust-the-first-baseline.html"
  - title: "Create text threads between objects"
    url: "https://helpx.adobe.com/illustrator/desktop/design-with-text/add-manage-text/create-text-threads-between-objects.html"
---

# Flow package copy through columns and panels

A two-column back panel and a narrow side panel can carry one continuous ingredient list.

1. Select a **100 mm** wide area type frame. Choose `Type > Area Type Options` and set **Inset Spacing 5 mm** to hold text away from the folds.
2. Set **Columns > Number 2**, **Gutter 4 mm** and clear **Fixed**. Each column is **(100 − 10 − 4) ÷ 2 = 43 mm** wide. Choose **Text Flow > Columns**.

![Divide the usable width · 5 mm inset on both sides · 43 mm + 4 mm + 43 mm](./assets/setup.svg)

3. Set **First Baseline** to **Cap Height** for uppercase Roman headings or **Em Box Height** for ideographic text. Use the same offset on adjoining panels.
4. Paste the copy with **Type (T)**. When the red plus appears, click the out port with **Selection (V)**, then click the empty side-panel path with the loaded cursor.
5. Choose `View > Show Text Threads` and select a frame to see the connection. Resize the first frame. With **Fixed** cleared, two columns remain and the excess flows onward.

![Connect two area type frames · Red plus marks overflow · Thread into the side panel](./assets/result.svg)
