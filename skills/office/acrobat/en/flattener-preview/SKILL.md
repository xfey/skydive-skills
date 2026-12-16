---
name: acrobat-flattener-preview
title: "Flattener Preview and rasterization boundaries"
description: "Find objects affected by transparency and balance vector detail against raster complexity."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Flattener Preview", "Transparency", "Rasterization"]
sources:
  - title: "Transparency flattening (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/transparency-flattening-acrobat-pro.html"
  - title: "PDF optimizer settings"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/optimize-pdfs/pdf-optimizer-settings.html"
---

# Flattener Preview and rasterization boundaries

Find objects affected by transparency and balance vector detail against raster complexity.

1. Open `All tools > Use print production > Flattener preview`. Use **Highlight > Transparent Objects**, then **All Affected Objects** to reveal adjacent text or paths that interact with transparency. Red is a preview overlay.

2. Raise **Raster/Vector Balance** toward 100 to preserve more vectors. Complex intersections can still rasterize. Refresh the preview and inspect **Rasterized Complex Regions** near fine lines and type.

![Transparent object → Shadow · Affected objects → Text + shadow · Rasterized region → Intersection](./assets/flattener-preview.svg)

3. Adobe suggests 600–1200 ppi for **Line Art and Text Resolution** and 150–300 ppi for **Gradient and Mesh Resolution**. **Convert All Text To Outlines** removes text editability and may thicken small characters.

4. Apply to a copy for workflows that need flattened transparency, such as PDF/X-1a. Keep live transparency for PDF/X-4 when accepted. Save a preset to reuse through **PDF Optimizer > Transparency**.
