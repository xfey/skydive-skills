---
name: after-effects-type-wiggly-accent
title: "Wiggly Selector range, frequency and correlation"
description: "Intersect selectors to limit random variation and control how independently characters move."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Wiggly Selector", "Intersect", "kinetic type", "correlation"]
sources:
  - title: "Animating text in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animating-text/text-animation/animating-text.html"
  - title: "School of Motion • Tutorial: Animating Type with Text Animators in After Effects"
    url: "https://schoolofmotion.com/blog/text-animators-after-effects"
---

# Wiggly Selector range, frequency and correlation

A Range Selector limits the affected indices. A Wiggly Selector below it varies the animator’s influence within that range.

1. Select `Text > Animate > Position`. Set a displacement on one or both axes, for example **0, 12** for vertical motion only.

2. In `Range Selector 1 > Advanced`, choose **Units > Index**, **Based On > Characters**, **Smoothness 0%**. **Start 2** and **End 5** affect characters 3–5. Spaces count.

![Selector stack · Start 2 • End 5 · Intersect · Position → 0](./assets/diagram.svg)

3. On the same animator choose `Add > Selector > Wiggly`. Keep it below the range and set its **Mode** to **Intersect**.

4. Set **Min Amount −100%**, **Max Amount 100%**, **Wiggles/Second 4**. At **Correlation 0%** letters move independently. At **100%** the word bobs as one block.

5. Key the animator’s Position from **0, 12** to **0, 0** over six frames to land exactly on the baseline. Reducing frequency alone can freeze a displaced letter.
