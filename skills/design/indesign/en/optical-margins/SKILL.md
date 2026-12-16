---
name: indesign-optical-margins
title: "Optical Margin Alignment and drop cap edges"
description: "Hang punctuation across a story and adjust the left edge of enlarged initials."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Story", "Optical Margin Alignment", "Drop Caps"]
sources:
  - title: "Apply and manage text formatting"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/composition-and-text-wrapping/apply-and-manage-text-formatting.html"
  - title: "Apply drop caps and text positioning"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/character-formatting/apply-drop-caps-text-positioning.html"
---

# Optical Margin Alignment and drop cap edges

Optical alignment shifts punctuation and angled letters slightly past the frame edge. The frame and margin guides stay fixed.

1. **Scope.** Click in a threaded frame and open `Type > Story`. Enable **Optical Margin Alignment**. All frames in the story share this setting.

2. **Size.** Enter the dominant type size, for example 10 pt for 10 pt body text. This reference size changes the overhang while preserving the type size.

![Geometric edge · Quote sits inside · Optical edge · Quote hangs beyond the guide](./assets/optical-margins.svg)

3. **Exception.** For a paragraph requiring a strict edge, select **Ignore Optical Margin** in the `Type > Paragraph` panel menu. Other paragraphs retain the story setting.

4. **Initials.** In **Drop Caps and Nested Styles** set lines and character count. **Align Left Edge** removes extra side space at the initial. **Scale for Descenders** accommodates tails below the baseline.
