---
name: indesign-package
title: "Package fonts, links, IDML and a print PDF"
description: "Collect editable layout dependencies and redirect the packaged document to its copied assets."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Package", "Document Fonts", "Links", "IDML", "PDF"]
sources:
  - title: "Package InDesign files for output"
    url: "https://helpx.adobe.com/indesign/desktop/print/preflight/package-files-for-output.html"
  - title: "Configure and use the preflight panel"
    url: "https://helpx.adobe.com/indesign/desktop/print/preflight/configure-and-use-the-preflight-panel.html"
  - title: "Can’t open documents in previous versions"
    url: "https://helpx.adobe.com/indesign/desktop/troubleshoot/file-and-output-issues/cant-open-in-previous-versions.html"
---

# Package fonts, links, IDML and a print PDF

Packaging creates a new folder around a copy of the INDD. Which resources travel with it depends on the selected options.

1. **Inventory.** Open `File > Package`. Inspect Fonts and Links and Images in the summary. Missing originals cannot be collected from preview data. Relink them in `Window > Links` before continuing.

2. **Graphics.** Choose Package and a destination. Enable Copy Linked Graphics and Update Graphic Links In Package together. The copied layout now resolves to its own Links folder. Include hidden and nonprinting content if variants need those files.

![Source document · External links and installed fonts · Package folder · INDD, Links, fonts + optional IDML/PDF](./assets/package.svg)

3. **Fonts.** Copy Fonts collects eligible installed font files in Document fonts. Adobe Fonts activations are excluded. Those families require activation on the receiving system. Font embedding in a PDF supplies no editable font files.

4. **Companions.** Enable Include IDML for interchange and Include PDF (Print) with the selected output preset for an appearance reference. Create Printing Instructions adds a report. Finish with Package.
