---
name: qgis-processing-toolbox
title: "Processing Toolbox outputs, in-place edits and history"
description: "Choose a new dataset or an edit to the active layer and recover parameters from history."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["New output", "Edit Features In-Place", "History", "Selected features only"]
sources:
  - title: "QGIS 3.44 · Processing Toolbox"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing/toolbox.html"
  - title: "QGIS 3.44 · Processing history"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing/history.html"
---

# Processing Toolbox outputs, in-place edits and history

Most Processing runs create a separate result. In-place mode narrows the toolbox to compatible edits.

1. Open **Processing → Toolbox** with **⌘⌥T** (**Ctrl+Alt+T**). Search by algorithm name and check the provider when names repeat. Double-click a result to open its parameters.

2. Set the input and **Selected features only** if required. Use the output menu for a temporary layer or specify a permanent file and table name before running.

![Where results go](./assets/controls.svg)

3. For direct edits select a writable vector layer, select the features to change and enable **Edit Features In-Place**. With no selection, compatible operations can affect the entire layer.

4. Undo an in-place change before saving layer edits. Switch off in-place mode to restore the full list. **Processing → History** with **⌘⌥H** (**Ctrl+Alt+H**) exposes previous runs and parameters.
