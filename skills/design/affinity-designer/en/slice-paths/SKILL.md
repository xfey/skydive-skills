---
name: affinity-designer-slice-paths
title: "Path tokens and continuous slice export"
description: "Generate unique filenames and reuse automatic export settings across slices."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Document name", "Slice name", "Scale suffix", "Continuous", "Path"]
sources:
  - title: "Affinity Designer 2 · Slices panel (Export Persona only)"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ExportPersona/slicesPanel.html"
  - title: "Affinity Designer 2 · Working with slices"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ExportPersona/exportSlices.html"
  - title: "Affinity Designer 2 · Exporting using Export Persona"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ExportPersona/exportPersona.html"
---

# Path tokens and continuous slice export

Generate unique filenames and reuse automatic export settings across slices.

1. Open **Export Persona > Slices** and expand a format’s size row. Open its additional properties to edit **Path**. Combine literal text, slash-separated folders, predefined tokens and custom variables.

2. Use **Document name** for a folder without the document extension. Follow it with **/**, **Slice name** and **Scale suffix**. A PNG named Mark yields `Mark.png` and `Mark@2x.png`. The 1x suffix is empty.

![Path tokens and continuous slice export · Document name · Slice name · Scale suffix](./assets/controls.svg)

3. For several absolute sizes add **Width** or **Height** to distinguish the outputs. Use **Copy export setup to clipboard** on the source and **Replace export setup from clipboard** on the target.

4. Check the intended slices, click **Export Slices (n)** and choose the folder. This unlocks **Continuous**. Enable it to rewrite affected files when slice content changes.
