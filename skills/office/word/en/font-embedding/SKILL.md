---
name: word-font-embedding
title: "Font embedding and editable character subsets"
description: "Choose full fonts or used glyphs for a portable document and recognize licensing and substitution limits."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Embed fonts", "Font subset", "OpenType", "TrueType"]
sources:
  - title: "Benefits of embedding custom fonts | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/fonts/benefits-of-embedding-custom-fonts"
  - title: "Save or convert to PDF or XPS in Office Desktop apps | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/collab-files/save-or-convert-to-pdf-or-xps-in-office-desktop-apps"
---

# Font embedding and editable character subsets

Embedding stores permitted font data in the Word document. A recipient can still encounter substitution if new characters fall outside an embedded subset.

1. In Microsoft 365 for Mac open `Word > Settings > Save > Font Embedding`. On Windows open `File > Options > Save > Preserve fidelity when sharing this document` and choose the document.

2. Enable **Embed fonts in the file**. Where offered, **Embed only the characters used** reduces size, especially for large CJK fonts. Clear it when others will add text in that font.

![Glyph availability after sharing](./assets/font-embedding.svg)

3. Windows **Do not embed common system fonts** relies on matching installations. Check font embedding permissions in macOS Font Book or the Windows Fonts details view if a font is omitted.

4. Save as `.docx`. OpenType and TrueType fonts can have restricted, print-only or editable permissions. PDF export has separate font handling, particularly with the Mac online converter.
