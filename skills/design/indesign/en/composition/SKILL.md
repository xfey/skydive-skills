---
name: indesign-composition
title: "Paragraph composers and justification limits"
description: "Balance line breaks with word spacing, letter spacing, glyph scaling and hyphenation limits."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Adobe Paragraph Composer", "Single-line Composer", "Justification", "Glyph Scaling"]
sources:
  - title: "Set text composition"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/composition-and-text-wrapping/set-text-composition.html"
  - title: "Adjust text spacing"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/adjust-text-spacing.html"
  - title: "Control glyph scaling"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/control-glyphing-scaling.html"
  - title: "Control hyphenation and word breaks"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/composition-and-text-wrapping/control-hyphenation-and-word-breaks.html"
---

# Paragraph composers and justification limits

The composer selects break points using the spacing latitude allowed by the paragraph.

1. **Composition.** In the `Type > Paragraph` menu choose **Adobe Paragraph Composer** to weigh breaks across the paragraph. Editing a late word can recompose earlier lines. **Adobe Single-line Composer** resolves each line in turn.

2. **Justification.** Apply justified alignment, then open **Justification** in the panel menu. Set Minimum, Desired and Maximum. Normal word spacing is 100%, normal added letter spacing 0%. Widening the range gives the composer more choices.

![Single-line Composer · Each line resolves independently · Paragraph Composer · Breaks redistribute across lines](./assets/composition.svg)

3. **Glyph Scaling.** Keep 100/100/100 for unchanged widths or try 97/100/103 for up to 3% width variation. This alters letter shapes as well as line length.

4. **Trade-offs.** In **Hyphenation**, limit consecutive hyphens and the characters required before and after a break. Enable `Preferences > Composition > H&J Violations` to locate lines that exceed spacing limits.
