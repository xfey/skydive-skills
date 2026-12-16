---
name: affinity-photo-layer-states-queries
title: "Layer states and rule-based queries"
description: "Recall visibility and effects or evaluate layer names, tags, types and lock status on demand."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["States", "Query", "Regular expressions", "Scope", "Layer name", "Show"]
sources:
  - title: "Affinity Photo 2 · Layer states"
    url: "https://affinity.help/photo2/en-US.lproj/pages/LayerOperations/layerStates.html"
  - title: "Affinity Photo 2 · States panel"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Panels/statesPanel.html"
---

# Layer states and rule-based queries

Recall visibility and effects or evaluate layer names, tags, types and lock status on demand.

1. Open **Window > States**. Set **Scope** to **Document** or **Selection** in Layers. Scope applies both when recording and when recalling a state.

2. Set layer and effect visibility, then click **Add new captured state**. Under **State Options**, independently enable **Visibility changes** and **Effects changes** before **Apply**.

![Layer states and rule-based queries · Scope · Layer name · Show](./assets/controls.svg)

3. **Update** recaptures only originally recorded layers in scope. Choose **Add new query** for changing sets. Enabled tag, type, name and lock criteria must all match.

4. For **Layer name**, enable **Regular expressions** and enter `^FX` to match a prefix. **Select** targets matches without changing visibility. **Show** or **Hide** changes it. **And show / hide others** gives nonmatches the opposite visibility.
