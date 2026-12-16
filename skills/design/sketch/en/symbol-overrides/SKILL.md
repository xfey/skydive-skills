---
name: sketch-symbol-overrides
title: "Instance overrides and source permissions"
description: "Swap nested components, text, images and styles and limit which override fields appear."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["overrides", "Text Style", "Layer Style", "nested Symbol", "Data"]
sources:
  - title: "Overrides"
    url: "https://www.sketch.com/docs/components-and-styles/overrides/"
  - title: "Components"
    url: "https://www.sketch.com/docs/components-and-styles/components/"
  - title: "Data"
    url: "https://www.sketch.com/docs/designing/data/"
---

# Instance overrides and source permissions

Select a Symbol instance (**Component** since 2026.4) and open **Inspector → Selection**. Hover a row to highlight all affected layers. **⌘**-click a child for narrower scope.

- Type a text override or clear it to restore the source. In **Images**, drop a file on the preview or click **Choose Image…**. The **Data** icon supplies text or image samples.

- In **Components**, pick a replacement for a nested instance. Click its chevron to reach that instance’s own overrides. **⇧⌘H** toggles a selected child’s visibility.

![One instance replaces an icon and label while the source stays intact](./assets/symbol-overrides.svg)

- Switch shared styles in **Text Attributes** or **Layer Styles**. Select a single text layer first for a local weight, color or alignment change.

- Hold **⌥** to reveal **Reset Overrides** per row. Reset beside **Selection** clears every override in the selection.

- On the source, open the gear → **Component Settings → Overrides**. Uncheck fields to hide and restrict them, or disable **Allow overrides**. For variants use **Variant Settings**.
