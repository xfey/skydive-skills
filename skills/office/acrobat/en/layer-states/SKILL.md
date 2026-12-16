---
name: acrobat-layer-states
title: "PDF layer visibility, print states and flattening"
description: "Separate temporary eye toggles from saved display rules and permanent layer consolidation."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Layer Properties", "Visibility", "Merge Layers", "Flatten Layers"]
sources:
  - title: "Edit layer properties"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/pdf-layers/layer-properties.html"
  - title: "Merge and flatten layers"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/pdf-layers/merge-layers.html"
---

# PDF layer visibility, print states and flattening

Separate temporary eye toggles from saved display rules and permanent layer consolidation.

1. Open `View > Show/Hide > Side panels > Layers` (Windows start in **Menu**). Click the eye to test combinations. Open the selected layer’s **Options > Layer Properties** to change saved behavior.

2. Set **Intent** to **View** for toggling. **Reference** keeps the layer visible during editing. Set **Default State** for opening and check whether **Visibility** overrides it.

![Eye icon → Current view · Layer Properties → View / Print / Export · Flatten Layers → Visible only](./assets/layer-states.svg)

3. Set **Print** and **Export** independently. A visible guide can be excluded from printing, while a hidden layer can be configured to print. Check print preview before assuming the eye controls output.

4. On a copy use **Options > Merge Layers** and choose a target to combine just selected layers. **Flatten Layers** keeps visible content, discards hidden content and removes all layer switching. Neither operation can be undone.
