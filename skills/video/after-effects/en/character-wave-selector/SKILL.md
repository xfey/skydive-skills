---
name: after-effects-character-wave-selector
title: "Expression Selector phase and character indexing"
description: "Use textIndex and textTotal to distribute animation phases over editable text."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Expression Selector", "textIndex", "sine wave", "kinetic typography"]
sources:
  - title: "Animating text in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animating-text/text-animation/animating-text.html"
  - title: "Expression language in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-expressions/expression-language-reference/expression-language-reference.html"
---

# Expression Selector phase and character indexing

**Expression Selector > Amount** evaluates once per character. `textIndex` starts at 1 and `textTotal` counts the selected text units.

1. On a line of point text choose `Text > Animate > Position`. Set the animator Position to **0, −24**. Leave the layer Position unchanged.

2. Choose `Add > Selector > Expression` in the same animator. Delete **Range Selector 1** so only the Expression Selector controls the line.

![Six characters per wave · 0.00 s · 0.25 s · 0.50 s](./assets/diagram.svg)

3. Expand **Expression Selector 1 > Amount**. Replace the default expression with `100*Math.sin(2*Math.PI*((time-inPoint)-(textIndex-1)/6))`.

4. The signed amount ranges from **−100% to 100%**. The first letter rises 24 px at 0.25 s. Replace **6** with `textTotal` for a single wavelength across the line.

5. Replace `time-inPoint` with `(time-inPoint)*2` to double the speed. To settle the line, key the animator Position from **0, −24** to **0, 0** over eight frames.
