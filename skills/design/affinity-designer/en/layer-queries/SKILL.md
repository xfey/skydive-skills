---
name: affinity-designer-layer-queries
title: "Layer queries by name, type, tag and lock"
description: "Save a rule that selects, isolates or hides matching layers as the document changes."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Layer tag", "Layer name", "Matching layers", "States", "Regular expressions"]
sources:
  - title: "Affinity Designer 2 · States panel"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Panels/statesPanel.html"
  - title: "Affinity Designer 2 · Layer states"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ObjectControl/layerStates.html"
  - title: "Affinity Designer 2 · Using regular expressions in Affinity"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Extras/regex.html"
---

# Layer queries by name, type, tag and lock

Save a rule that selects, isolates or hides matching layers as the document changes.

1. In **Window > States** choose the **Scope** and click **Add new query**. Name the rule. Each run evaluates the current layers, so new matches can be included automatically.

2. Enable **Layer tag**, **Layer type**, **Layer name** or **Lock status** as needed. All enabled criteria must pass. Multiple colors within one tag criterion are alternatives.

![Layer queries by name, type, tag and lock · Layer tag · Layer name · Matching layers](./assets/controls.svg)

3. **Layer name** normally matches the full name. Enable **Regular expressions** and enter `^Icon-` for names beginning with that prefix. Press **Return** (**Enter**). Use **is not** to exclude matches.

4. Click **Select**, **Show** or **Hide**. With **And show / hide others**, Show also hides nonmatches within scope. Leave it off to preserve unrelated visibility settings.
