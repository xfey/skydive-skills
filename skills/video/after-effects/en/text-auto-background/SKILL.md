---
name: after-effects-text-auto-background
title: "Text bounds and shape padding with sourceRectAtTime()"
description: "Use local text bounds to calculate rectangle size and center as the content or alignment changes."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["sourceRectAtTime", "responsive text", "expressions", "padding"]
sources:
  - title: "Expression language in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-expressions/expression-language-reference/expression-language-reference.html"
  - title: "School of Motion • Anchor Point Expressions in After Effects"
    url: "https://schoolofmotion.com/blog/anchor-point-expressions-in-after-effects"
---

# Text bounds and shape padding with sourceRectAtTime()

`sourceRectAtTime(time,false)` returns a rectangle in layer coordinates. Its `left` and `top` can be negative. Use both offsets when computing the center.

1. Add `Layer > New > Shape Layer` below point text. Set **Parent & Link** to the text layer. Set the child’s **Anchor Point** and **Position** to **0, 0**, Scale to **100%** and Rotation to **0°** so both coordinate systems coincide.

2. In **Contents** use **Add** to add **Rectangle** and **Fill** at the root. Expand **Rectangle Path 1** and unlink Size dimensions.

![Local text bounds · Glyph bounds · 24 px padding · Updated text](./assets/diagram.svg)

3. **Option-click** (Windows **Alt-click**) the **Size** stopwatch. Enter `const r=parent.sourceRectAtTime(time,false); [r.width+48,r.height+24]`.

4. On the rectangle path’s **Position** enter `const r=parent.sourceRectAtTime(time,false); [r.left+r.width/2,r.top+r.height/2]`.

5. The constants **48** and **24** add **24 px** per side and **12 px** above and below. To hold the height fixed, replace `r.height+24` and the vertical center with constants.
