---
name: illustrator-freeform-gradient
title: "Freeform Gradient: point spread and connected color stops"
description: "Freeform Gradient combines independent color points and curved lines of stops within a single fill."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Freeform Gradient, Points, Lines, Spread]
sources:
  - title: "Apply freeform gradients"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/create-and-edit-gradients/create-and-apply-freeform-gradients.html"
  - title: "Recolor artwork"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-colors/modify-colors/recolor-artwork.html"
---

# Freeform Gradient: point spread and connected color stops

Use points for local color and lines for continuous transitions. Both modes can coexist in one fill.

1. **Add points.** Activate the fill and open `Window > Gradient` or double-click **Gradient (G)**. Select **Freeform Gradient > Draw > Points**. Click inside the shape to add a stop and double-click to recolor it.
2. **Adjust reach.** Select a point and drag its dotted circle handle or change **Spread**. Increasing it from 10% to 40% extends the color farther into adjacent areas.

![Same cyan stop, different reach · Spread 10% · Spread 40%](./assets/setup.svg)

3. **Draw a line.** Switch **Draw** to **Lines**. Two clicks form a straight connection. A third stop creates a curve. Press **Esc** before starting another line.
4. **Reshape.** Drag a stop to bend the line, or click the end stops of two lines in sequence to connect them. Select a stop and press **Delete** to remove it.
5. **Control the transition.** Line stops support **Opacity** but lack **Spread**. Switch back to **Points** and add neighboring colors to limit the line’s influence without changing the outline.

![A line of color stops · Third stop bends the line · Dark points contain the glow](./assets/result.svg)
