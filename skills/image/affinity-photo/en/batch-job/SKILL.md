---
name: affinity-photo-batch-job
title: "Batch Job sizing, formats and applied macros"
description: "Combine a macro sequence with format-specific dimensions and parallel image processing."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Batch Job", "Parallel processing", "Aspect", "Sources", "Applied Macros", "Output"]
sources:
  - title: "Affinity Photo 2 · Batch jobs"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Macros_Batch/batchjobs.html"
  - title: "Affinity Photo 2 · Expressions for field input"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Workspace/expressions.html"
  - title: "Affinity Photo 2 · Macros"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Macros_Batch/macros.html"
---

# Batch Job sizing, formats and applied macros

Combine a macro sequence with format-specific dimensions and parallel image processing.

1. Choose **File > New Batch Job > Add**. Under **Output**, choose a destination and enable each required format. Open the options beside each format to configure encoding independently.

2. Set **Width** and **Height** in each format row. Keep **Aspect** checked to preserve proportions. For example, use a 2048 px width for JPEG and leave the TIFF size unset to keep its pixel dimensions.

![Batch Job sizing, formats and applied macros · Sources · Applied Macros · Output](./assets/controls.svg)

3. Where the dimension field accepts expressions, `1024*2` gives 2048. Press **Return** (**Enter**) to resolve orange input. Red indicates an invalid expression. For per-file relative sizing, **Resize Document** accepts `50%`.

4. Select each saved entry in **Available Macros**, click **Apply** and check the order in **Applied Macros**. **Parallel processing** distributes images across processor threads. Click **OK** to run.
