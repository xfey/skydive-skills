---
name: after-effects-type-range-reveal
title: "Range Selector opacity and per-character transitions"
description: "Animate selection boundaries and switch between stepped and gradual opacity changes."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Range Selector", "typewriter", "text animator", "opacity"]
sources:
  - title: "Animating text in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animating-text/text-animation/animating-text.html"
  - title: "School of Motion • Tutorial: Animating Type with Text Animators in After Effects"
    url: "https://schoolofmotion.com/blog/text-animators-after-effects"
---

# Range Selector opacity and per-character transitions

An animator changes selected characters. As **Start** increases, characters leave the range and return to their original state.

1. Expand a text layer in the Timeline. Choose `Text > Animate > Opacity`. Set **Animator 1 > Opacity** to **0%**. Leave layer opacity at 100%.

2. Expand **Range Selector 1**. With **End 100%** and **Offset 0%**, key **Start** from **0% to 100%** over the reveal interval. Reverse the keys to hide the characters.

![Start • selected characters stay hidden · 0% · 50% · 100%](./assets/diagram.svg)

3. Under **Advanced**, set **Shape** to **Square**, **Smoothness** to **0%**. Use linear keys for an even typing cadence.

4. Choose **Based On > Characters Excluding Spaces** to skip silent beats. Use **Words** for a word at a time in space-delimited copy.

5. For a soft entrance, use the same animator’s `Add > Property > Position`. Set **0, 32** and restore **Smoothness 100%**. Each glyph rises as it leaves the range.
