---
name: gimp-pdf-pages
title: "PDF page order and text rasterization"
description: "Export a composite or turn layers into ordered pages while controlling font rendering."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["PDF", "Layers", "Ordered pages", "Text choice", "Output"]
sources:
  - title: "GIMP 3.0 — Export As…"
    url: "https://docs.gimp.org/3.0/en/gimp-file-export-as.html"
  - title: "gimp/plug-ins/common/file-pdf-export.c at GIMP_3_0_0 · GNOME/gimp · GitHub"
    url: "https://github.com/GNOME/gimp/blob/GIMP_3_0_0/plug-ins/common/file-pdf-export.c"
---

# PDF page order and text rasterization

PDF page size follows the image’s print dimensions. The exporter can interpret a layer stack as a page sequence.

`File > Export As` · **Cmd+Shift+E** (Windows/Linux **Ctrl+Shift+E**)

1. Set `Image > Print Size` first and enter a **.pdf** destination. Decide which hidden layers should be excluded.
2. Leave **Layers as pages** off for a single composite. Enable it for pages ordered from bottom layer upward.
3. Use reverse order for top-first output. Restrict pages to root layers when nested groups should remain together.

![Layers · Ordered pages · Text choice](./assets/diagram.svg)

4. Keep text as text when fonts render correctly. Convert text layers to images when substitution or layout drift matters more than text selection.
5. Open the PDF to compare page count, page size and line breaks. A rasterized page needs enough pixels at the intended physical dimensions.
