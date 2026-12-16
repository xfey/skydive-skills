---
name: affinity-designer-area-perimeter
title: "Area, holes and selected edge lengths"
description: "Read net areas and sum individual straight segments without creating dimension objects."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Area", "Full edges", "Cusped Segments", "Area Tool"]
sources:
  - title: "Affinity Designer 2 · Measuring"
    url: "https://affinity.help/designer2/en-US.lproj/pages/DesignAids/measuring.html"
  - title: "Affinity Designer 2 · Area Tool"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Tools/tools_area.html"
  - title: "Affinity Designer 2 · Drawing scale"
    url: "https://affinity.help/designer2/en-US.lproj/pages/GetStarted/drawingScale.html"
---

# Area, holes and selected edge lengths

Read net areas and sum individual straight segments without creating dimension objects.

1. Open **Measure Tool > Area Tool** from the tool flyout. Confirm **Drawing Scale** for the active board. Hover inside a closed shape to hatch the measured region. Holes are excluded from area.

2. Click to select and **Shift-click** to add or remove objects. Blue marks included objects. Read **Total** on the context toolbar for disjoint shapes and hover to isolate one reading.

![Area, holes and selected edge lengths · Area · Full edges · Cusped Segments](./assets/controls.svg)

3. Set **Perimeter Mode > Full edges** and hover over an outline for its full length. Compare the perimeter with **Including holes** to account for internal boundaries. Open curves report length.

4. Switch to **Cusped Segments**. Hover over a straight edge, then click successive or nonadjacent edges to mark them red. **Selected edges** reports their combined length. Readouts are temporary.
