---
name: qgis-batch-processing
title: "Batch processing rows and automatic output names"
description: "Fill parameter columns, derive unique output paths and reload saved batch settings."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Inputs", "Fill Down", "Outputs", "Execute as Batch Process", "Autofill settings"]
sources:
  - title: "QGIS 3.44 · Batch processing"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing/batch.html"
  - title: "QGIS 3.44 · Processing Toolbox"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing/toolbox.html"
---

# Batch processing rows and automatic output names

Each batch row is an independent run of the same algorithm. Columns correspond to its parameters.

1. Right-click an algorithm in **Processing → Toolbox** and choose **Execute as Batch Process**. Populate the input column from open layers or select several files to create rows.

2. Set a shared parameter in the first row. Use **Autofill → Fill Down** on that column to copy it. For varying values use the expression option and reference other column variables from the editor.

![One algorithm across rows](./assets/controls.svg)

3. Choose a destination for the first output. In **Autofill settings** append a sequential number or a distinguishing input parameter. Repeated basenames in different folders can still collide.

4. Save the batch parameters as JSON for later loading. For many outputs turn off automatic layer loading before running. Subsequent rows take their own inputs independently.
