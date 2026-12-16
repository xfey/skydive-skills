---
name: acrobat-output-preview
title: "Output Preview, separations and ink limits"
description: "Simulate stock and overprint, isolate plates and identify objects over the total ink limit."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Output Preview", "Separations", "Total Area Coverage", "Object Inspector"]
sources:
  - title: "Preview output (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/previewing-output-acrobat-pro.html"
  - title: "Color-managing documents"
    url: "https://helpx.adobe.com/acrobat/using/color-managing-documents.html"
  - title: "Print color separations in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/print-documents/color-print-quality/print-color-separations.html"
---

# Output Preview, separations and ink limits

Simulate stock and overprint, isolate plates and identify objects over the total ink limit.

1. Choose `All tools > Use print production > Output preview` (classic `Tools > Print Production`). Set **Simulation Profile** to the press ICC profile. Toggle **Simulate Overprinting**, **Simulate Paper Color** and **Simulate Black Ink** for a soft proof.

2. Set **Preview > Separations**. Toggle individual process and spot plates. A plate viewed alone appears black for contrast. Turn off K to find small black type that still appears on C, M or Y.

![C + M + Y → 60 + 60 + 60 · Black → 100 K · Total Area Coverage → 280%](./assets/output-preview.svg)

3. Enable **Total Area Coverage**, enter the printer’s limit and choose a warning color. The sum of 60C, 60M, 60Y and 100K is 280%. **Sample Size** affects cursor readings only, leaving warnings unchanged.

4. Switch to **Color Warnings** for rich black or overprint. In **Object Inspector** click the suspect object for color space, resolution and other properties. `⌥`-click (Windows `Alt`-click) adds a comment with readings.
