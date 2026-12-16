---
name: indesign-kerning-tracking
title: "Metrics, optical kerning and tracking"
description: "Choose font pairs or shape-based spacing and distinguish pair corrections from range adjustments."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Kerning", "Tracking", "Metrics", "Optical"]
sources:
  - title: "Adjust kerning between characters"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/adjust-kerning.html"
  - title: "Adjust text spacing with tracking"
    url: "https://helpx.adobe.com/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/adjust-tracking.html"
---

# Metrics, optical kerning and tracking

Kerning sets space between two characters. Tracking adds spacing across a selection, on top of the pair settings.

1. **Metrics.** Open `Type > Character` and choose **Metrics** under Kerning to use pairs supplied by the font. A pair without data receives no font-specific correction.

2. **Optical.** Select a range and choose **Optical** to calculate spacing from adjacent shapes, particularly across font or size changes.

![Pair correction · One interval changes · Tracking · Every interval changes](./assets/kerning-tracking.svg)

3. **Manual pair.** Put the insertion point between two letters. Use `⌥←/→` (`Alt+←/→`) to close or open the pair. Set the step in `Preferences > Units & Increments > Kerning/Tracking`.

4. **Range.** Select characters to adjust Tracking with the same keys. Values use thousandths of an em. At 20 pt, +25 adds 0.5 pt per interval. Zero tracking retains kerning.
