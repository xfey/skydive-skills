---
name: after-effects-type-path-loop
title: "Text on a path — alignment, margins and direction"
description: "Bind text to a mask path, set character orientation and animate travel with First Margin."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["text on path", "First Margin", "circular type", "loop"]
sources:
  - title: "Animating text in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animating-text/text-animation/animating-text.html"
  - title: "Animate text in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animating-text/text-animation-examples/examples-resources-text-animation.html"
---

# Text on a path — alignment, margins and direction

Path Options uses a mask on the text layer. Paragraph alignment determines which margin controls the text’s position.

1. Select a point text layer. Draw an open or closed mask with **Pen Tool (G)** or a shape tool and set its mode to **None**. Set left alignment in `Window > Paragraph` to use **First Margin**.

2. Assign the mask under `Text > Path Options > Path`. **Perpendicular To Path** follows the tangent. **Force Alignment** distributes the characters between both margins.

![First Margin · 0 px · 314 px · 628 px](./assets/diagram.svg)

3. **Reverse Path** changes path direction. Adjust **Baseline Shift** in `Window > Character` for perpendicular clearance without editing the path.

4. With **Force Alignment** off, animate **First Margin** for left alignment or **Last Margin** for right alignment. Reverse the sign of the change to reverse travel without flipping the glyphs.

5. For one loop on a closed path, change the margin by the path length using linear keys. For a circle this equals **π × diameter**. Exclude the repeated end frame from the render.
