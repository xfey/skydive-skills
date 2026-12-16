---
name: illustrator-radial-repeat
title: "Radial Repeat: instance count, radius and split handles"
description: "Radial Repeat distributes linked instances around a center and controls overlap, angular pitch and open sectors independently."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Radial Repeat, radius, instances, splitters]
sources:
  - title: "Create radial repeats"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/create-and-edit-patterns/create-radial-repeats.html"
  - title: "Set radial repeat options"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/create-and-edit-patterns/set-radial-repeat-options.html"
---

# Radial Repeat: instance count, radius and split handles

One source drives every instance. The count sets angular spacing, while the radius sets distance from the center.

1. **Create.** For a multipart source, group it with **Cmd+G** (Windows **Ctrl+G**). Select the source and choose `Object > Repeat > Radial`.
2. **Set pitch.** Drag the instance handle or use `Object > Repeat > Options` > **Number of instances**. A full circle with N instances has an angular pitch of **360° ÷ N**. At 12 instances the interval is 30°.

![Radial Repeat · angular spacing · One source object · 12 instances at 30° intervals](./assets/setup.svg)

3. **Set radius.** Drag the circular radius handle inward for closer spacing or enter **Radius** in the options. A bounding-box corner scales the entire repeat, including the source shapes.
4. **Open a sector.** Drag the splitters on the circle to omit instances without redistributing the rest. **Reverse Overlap** changes which neighbor appears on top when shapes intersect.
5. **Edit or expand.** Double-click an instance and adjust the source with **Direct Selection (A)**. All copies update. Press **Esc** to exit. `Object > Expand` converts the repeat into ordinary grouped artwork.

![Radius and split handles · Smaller radius, same instance size · Splitters omit a sector](./assets/result.svg)
