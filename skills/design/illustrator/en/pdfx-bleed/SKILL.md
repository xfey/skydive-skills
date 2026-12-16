---
name: illustrator-pdfx-bleed
title: "Export a full-bleed business card as PDF/X-4"
description: "Separate trim from bleed, set mark offsets and preserve a printer-approved PDF/X output intent."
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
  - title: "How To Prepare a Business Card Design for Print"
    url: "https://blog.spoongraphics.co.uk/tutorials/how-to-prepare-a-business-card-design-for-print"
---

# Export a full-bleed business card as PDF/X-4

For a **90 × 54 mm** card with **3 mm** bleed on every edge, artwork spans **96 × 60 mm**. Keep the artboard at trim size.

1. Open `File > Document Setup` with **Option+Cmd+P** (Windows **Alt+Ctrl+P**). Link the four **Bleed** fields and enter **3 mm**, or the printer’s value.
2. Extend every edge-to-edge background to the red bleed guide. Keep text inside the trim, for example **5 mm** in from each edge. Bleed settings alone add no image content.

![Trim stays at 90 × 54 mm · 5 mm inset for type · 3 mm bleed gives 96 × 60 mm](./assets/setup.svg)

3. Choose `File > Save a Copy`, select **Adobe PDF** and specify the artboards. If the printer accepts live transparency, select the **PDF/X-4** preset.
4. In **Marks and Bleeds** enable **Use Document Bleed Settings**. Add **Trim Marks** only when requested. Set **Offset** at least as large as the bleed to keep marks outside it.
5. In **Output** match **Output Intent Profile Name** to the agreed print condition. Keep spot inks as spots where required. Save the PDF and compare its trim and bleed dimensions.

![Keep printer marks outside the bleed · Insufficient offset · Offset at least 3 mm](./assets/result.svg)
