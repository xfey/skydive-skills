---
name: illustrator-pdfx-bleed
title: "PDF/X-4 output: trim, bleed, mark offsets and output intent"
description: "PDF/X-4 preserves live transparency while the artboard, bleed and output profile define print boundaries and color conditions."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [PDF/X-4, bleed, trim marks, output intent, prepress]
sources:
  - title: "Save and export Adobe PDF files"
    url: "https://helpx.adobe.com/illustrator/desktop/save-and-export/export-files-to-different-formats/save-and-export-adobe-pdf-files.html"
  - title: "Adobe PDF presets"
    url: "https://helpx.adobe.com/illustrator/desktop/save-and-export/export-files-to-different-formats/adobe-pdf-presets.html"
  - title: "PDF marks, bleeds, and color output options"
    url: "https://helpx.adobe.com/illustrator/desktop/save-and-export/export-files-to-different-formats/pdf-marks-bleeds-and-color-output-options.html"
---

# PDF/X-4 output: trim, bleed, mark offsets and output intent

The artboard sets trim size. Bleed extends the exported area beyond trim. An internal safety margin is a separate layout decision.

1. **Set bleed.** Open `File > Document Setup` (**Option+Cmd+P**, Windows **Alt+Ctrl+P**). Enter the printer’s **Bleed** values and extend edge artwork to the red guides. The setting alone adds no artwork.
2. **Calculate boxes.** With equal bleed b, the bleed box measures **(W + 2b) × (H + 2b)**. A 90 × 54 mm trim with 3 mm bleed gives 96 × 60 mm. A 5 mm inset leaves 80 × 44 mm inside.

![Trim stays at 90 × 54 mm · 5 mm inset for type · 3 mm bleed gives 96 × 60 mm](./assets/setup.svg)

3. **Select a preset.** Choose `File > Save a Copy` > **Adobe PDF**, specify the artboards and select the agreed **PDF/X-4** preset for live transparency and color-managed output.
4. **Position marks.** In **Marks and Bleeds** enable **Use Document Bleed Settings**. Add **Trim Marks** only if requested. Set **Offset** at least as large as the bleed to keep marks outside it.
5. **Set output intent.** In **Output**, match **PDF/X Output Intent Profile Name** to the agreed printing condition. Review color conversion separately and preserve required spot plates.

![Keep printer marks outside the bleed · Insufficient offset · Offset at least 3 mm](./assets/result.svg)
