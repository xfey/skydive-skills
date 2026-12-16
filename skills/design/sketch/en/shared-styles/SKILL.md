---
name: sketch-shared-styles
title: "Text and Layer Style synchronization"
description: "Publish local edits, discard overrides or keep a layer’s appearance while breaking its style link."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Text Styles", "Layer Styles", "Update", "Reset Overrides", "Detach"]
sources:
  - title: "Text Styles"
    url: "https://www.sketch.com/docs/components-and-styles/text-and-layer-styles/text-styles/"
  - title: "Layer Styles"
    url: "https://www.sketch.com/docs/components-and-styles/text-and-layer-styles/layer-styles/"
---

# Text and Layer Style synchronization

Select formatted text or a styled shape and click **Inspector → Appearance → Create**. Name the Text Style or Layer Style and press **Return**.

- Choose whether a Text Style includes color and alignment. New styles exclude them by default. Change that default in **Sketch → Settings → General**.

- Apply the style through the **Appearance** style picker. Editing a linked property adds an asterisk beside the style name.

![Update sends changes to the style, Reset restores them and Detach stops sync](./assets/shared-styles.svg)

- **Update** writes the edits into the local shared style and syncs other layers using it. Check the property scope before propagating changes.

- **More → Reset Overrides** restores the style on this layer. **Detach from Style** preserves the modified look and drops the link. Both are also under **Layer → Shared Style**.

- For Library styles, **Unlink from Library** creates a local style. **Unlink and Update Style** additionally writes the selected layer’s changes to that local definition.
