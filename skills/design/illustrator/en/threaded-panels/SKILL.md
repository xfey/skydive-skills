---
name: illustrator-threaded-panels
title: "Area Type Options: columns, insets and threaded text"
description: "Area Type Options divide usable frame width into columns, and threaded ports route overflow to another frame."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Area Type, threaded text, columns, inset spacing]
sources:
  - title: "Add rows and columns to text"
    url: "https://helpx.adobe.com/illustrator/desktop/design-with-text/add-manage-text/add-rows-and-columns-to-text.html"
  - title: "Add margins to text and adjust the first baseline"
    url: "https://helpx.adobe.com/illustrator/desktop/design-with-text/add-manage-text/add-margins-to-text-and-adjust-the-first-baseline.html"
  - title: "Create text threads between objects"
    url: "https://helpx.adobe.com/illustrator/desktop/design-with-text/add-manage-text/create-text-threads-between-objects.html"
---

# Area Type Options: columns, insets and threaded text

Columns control flow inside one area. Threads connect separate areas into one editable text flow.

1. **Define the area.** Drag with **Type (T)** to create a frame. Select it and open `Type > Area Type Options`. Set **Inset Spacing**, then **Columns > Number** and **Gutter**.
2. **Calculate span.** For frame width W, equal insets i, gutter g and N columns, each span is **[W − 2i − (N − 1)g] ÷ N**. With 100 mm width, 5 mm insets and a 4 mm gutter, two columns are 43 mm each.

![Divide the usable width · 5 mm inset on both sides · 43 mm + 4 mm + 43 mm](./assets/setup.svg)

3. **Choose resize behavior.** Enable **Fixed** to preserve column width and let the count change. Clear it to keep the count and resize columns. Set **Text Flow** to follow columns or rows.
4. **Thread.** A red plus marks overflow. With **Selection (V)** click the out port and use the loaded text cursor to click another area’s path. Text continues there automatically.
5. **Inspect flow.** Choose `View > Show Text Threads` and select a linked frame. Changing text, width or insets reflows the following frames in thread order.

![Thread area type frames · Red plus marks overflow · Click the next frame to link](./assets/result.svg)
