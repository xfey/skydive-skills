---
name: davinci-resolve-adjustment-compound-clips
title: "Adjustment Clip coverage and Compound Clip nesting"
description: "Apply an effect across lower tracks or enclose specific clips in an editable nested timeline."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Adjustment Clip", "Compound Clip", "Decompose in Place"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 907–911, 1013"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=907"
---

# Adjustment Clip coverage and Compound Clip nesting

An adjustment clip acts on the composite beneath its duration. A compound clip contains only the selected timeline items.

1. On Edit (**Shift+4**), drag `Effects > Toolbox > Effects > Adjustment Clip` above the affected tracks. Trim its edges to the exact interval and apply a Resolve FX filter or a grade to it.

2. Move titles above that clip to exclude them. Moving the adjustment changes which pixels get processed. Drag it to the Media Pool to reuse its settings.

3. To group specific items select them across tracks, right-click → `New Compound Clip`, name it and click `Create`. Transform the resulting clip as a unit.

![Adjustment above two cuts versus two items inside a compound clip](./assets/diagram.svg)

4. Right-click the compound → `Open in Timeline` to edit its contents. Edits there propagate to other uses of that compound. Outer Inspector transforms belong to each instance.

5. `Decompose in Place` expands the components back into tracks at that occurrence. Keep the container when a grade depends on the flattened composite.
