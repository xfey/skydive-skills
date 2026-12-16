---
name: qgis-label-rules-placement
title: "Rule-based labeling and placement candidates"
description: "Set distinct text, scale ranges and placement priorities for points, lines and polygons."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Rule-based Labeling", "Placement", "Around Point", "Curved", "Priority"]
sources:
  - title: "QGIS 3.44 · Vector layer properties"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/vector_properties.html#rule-based-labeling"
  - title: "QGIS 3.44 · Label settings"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/style_library/label_settings.html#placement-tab"
---

# Rule-based labeling and placement candidates

Label rules decide which text enters placement. Available space and obstacle settings determine what fits.

1. Open **F7 → Labels**. For **Single Labels** choose a field under **Value** or an expression such as `coalesce("name","code")`. Use **Rule-based Labeling** and **+** for separate filters and scale ranges.

2. Inside each rule set the text and **Placement**. **Around Point** tries several directions. **Offset from Point** favors the specified quadrant and offsets.

![Placement by geometry](./assets/controls.svg)

3. On lines choose **Parallel** for straight text aligned to a segment or **Curved** to follow bends. For polygons choose **Horizontal** to keep lines of text level.

4. Overlapping rule filters can submit several labels. Use mutually exclusive filters where one is wanted. Toggle **Show Unplaced Labels** in the label toolbar to locate conflicts before adjusting priority or distance.
