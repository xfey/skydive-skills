---
name: lightroom-classic-hdr-output
title: "HDR editing, SDR preview and gain-map JPEG export"
description: "HDR Output preserves brightness above standard white and provides a separate rendering for SDR displays."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["HDR Output", "SDR Preview", "JPEG", "AVIF"]
sources:
  - title: "Edit and Export in HDR - Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/hdr-output.html"
  - title: "How to export Lightroom Classic files to disk or CD"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/export-photos/export-files-disk-or-cd.html"
---

# HDR editing, SDR preview and gain-map JPEG export

**Develop > Basic > HDR** enables extended editing for a single raw or merged file. Use an HDR-capable display with HDR enabled to see the actual highlight separation.

1. Read the vertical divider in the expanded histogram as SDR white. Each stop to the right doubles relative luminance. A **+2** highlight is four times reference white.

2. Adjust **HDR Limit** to cap headroom. Enable **Visualize HDR** to distinguish above-white content from areas beyond the display’s capability.

![SDR · Reference white · HDR · +2 EV](./assets/controls.svg)

3. Turn on **Preview for SDR Display**. Use the SDR settings to compress highlights and maintain midtone brightness, then switch back to inspect the HDR version.

4. Open **File > Export** with **Cmd+Shift+E** (Windows **Ctrl+Shift+E**). Under **File Settings** enable **HDR Output** for JPEG with gain map, AVIF or JPEG XL. An SDR-only export uses the SDR rendition.
