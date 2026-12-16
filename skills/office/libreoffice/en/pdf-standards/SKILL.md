---
name: libreoffice-pdf-standards
title: "PDF/A, tagged PDF and PDF/UA"
description: "Choose archival conformance and export accessible document structure."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice PDF", "PDF/A", "Tagged PDF", "PDF/UA"]
sources:
  - title: "PDF Export General"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/ref_pdf_export_general.html"
  - title: "Universal Accessibility (PDF Export)"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/ref_pdf_export_universal_accessibility.html"
  - title: "Accessibility Check"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/01/accessibility_check.html"
---

# PDF/A, tagged PDF and PDF/UA

In Writer open `Tools > Accessibility Check` to locate issues such as missing alternative text or skipped heading levels.

1. Choose `File > Export As > Export as PDF`. For long-term preservation choose the requested PDF/A profile under PDF version.

2. PDF/A requires embedded font information and forbids encryption. Choose a regular PDF version if an opening password is required.

![PDF/A · Tagged PDF · PDF/UA](./assets/pdf-standards.svg)

3. **Tagged PDF** adds structural information for headings, paragraphs and other elements. Source styles and reading order determine its usefulness.

4. **Universal Accessibility (PDF/UA)** enables tagging automatically. Address export warnings and check language, text alternatives and navigation in the source.
