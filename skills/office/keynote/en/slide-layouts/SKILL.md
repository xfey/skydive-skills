---
name: keynote-slide-layouts
title: "Slide layout inheritance and local overrides"
description: "Separate shared artwork from replaceable content and reset local formatting without losing slide text."
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Slide Layout", "Allow layering", "Reapply Layout to Slide"]
sources:
  - title: "Add and edit slide layouts in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/add-and-edit-slide-layouts-tan7a2b69972/mac"
  - title: "Apply a slide layout in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/apply-a-slide-layout-tan584189747/mac"
  - title: "Keyboard shortcuts for Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/keyboard-shortcuts-tanfde4a3e6d/mac"
---

# Slide layout inheritance and local overrides

Separate shared artwork from replaceable content and reset local formatting without losing slide text.

1. Choose `View > Edit Slide Layouts` (⇧⌘E). Select a layout and press Return to create a variant. Double-click its name to rename it.

2. Add shared artwork directly to the layout. Changes propagate to every slide using it. Only objects defined as placeholders can be edited on individual slides.

3. Click the layout background and enable **Allow layering** in Format to let slide objects sit beneath layout objects. Click **Done**.

![Layout — Fixed artwork · Slide — Local position · Reapply — Content retained](./assets/diagram.svg)

4. Select slide thumbnails and use `Format > Slide Layout` to switch layouts. Moving a placeholder here affects only the selected slide.

5. ⌃-click a thumbnail and choose **Reapply Layout to Slide** to restore placeholder positions, styles, visibility and background. This command is unavailable in shared presentations.
