---
name: indesign-idml-exchange
title: "IDML interchange and earlier InDesign versions"
description: "Export editable markup for an earlier version, rebuild a native document and trace conversion differences."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["IDML", "INDD", "Backward Compatibility", "Package"]
sources:
  - title: "Can’t open documents in previous versions"
    url: "https://helpx.adobe.com/indesign/desktop/troubleshoot/file-and-output-issues/cant-open-in-previous-versions.html"
  - title: "Save documents"
    url: "https://helpx.adobe.com/indesign/desktop/save-export-and-publish/save-and-export/save-documents.html"
  - title: "Package InDesign files for output"
    url: "https://helpx.adobe.com/indesign/desktop/print/preflight/package-files-for-output.html"
---

# IDML interchange and earlier InDesign versions

INDD is version-specific. IDML stores an XML-based document description that InDesign CS4 and later can interpret.

1. **Export.** Save the source INDD. Choose `File > Export` with `⌘E` (`Ctrl+E`) and select **InDesign CS4 or later (IDML)**. Save the `.idml` alongside the native file.

2. **Dependencies.** External links and fonts remain dependencies. Use `File > Package` with Include IDML, Copy Linked Graphics and Include PDF (Print) to keep sources and a visual reference together.

![Interchange · Newer INDD → editable markup · Earlier version · Open IDML and save a native copy](./assets/idml-exchange.svg)

3. **Rebuild.** In the receiving version choose `File > Open` and select the IDML. Use Save As to create a new native INDD for that version. The original document remains available for later-version features.

4. **Differences.** Resolve missing fonts and links in Preflight. Compare page count, overset and line endings against the print PDF. Unsupported effects, interactive objects or type settings may be simplified or omitted.
