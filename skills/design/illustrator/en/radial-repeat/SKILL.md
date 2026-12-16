---
name: illustrator-radial-repeat
title: "Construct a live twelve-petal rosette"
description: "Set angular spacing by instance count and tune overlap with the radius and split handles."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Radial Repeat, rosette, instances, symmetry]
sources:
  - title: "Create radial repeats"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/create-and-edit-patterns/create-radial-repeats.html"
  - title: "Set radial repeat options"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/create-and-edit-patterns/set-radial-repeat-options.html"
---

# Construct a live twelve-petal rosette

One petal controls the ring. Change the repetition radius to vary the central opening without redrawing the petal.

1. Group a pointed petal and its vein with **Cmd+G** (Windows **Ctrl+G**). Point its tip upward and choose `Object > Repeat > Radial`.
2. Select the repeat and open `Object > Repeat > Options`. Set **Number of instances 12** and **Radius 60 px**. The angular interval is **360° ÷ 12 = 30°**.

![Use one source for a full circle · Petal and vein grouped · 12 instances at 30° intervals](./assets/setup.svg)

3. Drag the circular radius handle inward until neighboring bases overlap. The corner handle scales the entire arrangement, including the petals.
4. Double-click a petal, then use **Direct Selection (A)** to broaden one shoulder. All twelve instances follow. Press **Esc** to leave isolation.
5. For an open wreath drag a splitter on the circle to hide a sector. Changing the instance count instead redistributes petals around the ring.

![Adjust the opening · Smaller radius, tighter center · Split the ring to leave a gap](./assets/result.svg)
