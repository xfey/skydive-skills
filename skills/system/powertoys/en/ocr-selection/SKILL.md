---
name: powertoys-ocr-selection
title: "Select an OCR language and reposition Text Extractor"
description: "Match recognition to the visible script and move a capture without resizing it."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Text Extractor", "OCR language packs", "Shift selection"]
sources:
  - title: "Text Extractor · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/text-extractor"
---

# Select an OCR language and reposition Text Extractor

Match recognition to the visible script and move a capture without resizing it.

1. Set **PowerToys Settings > Text Extractor > Preferred language** to the language shown on screen. Only installed Windows OCR languages are available.

2. For a missing language, open **Windows Settings > Time & language > Language & region > Add a language**. Install its language features and confirm the OCR capability is present. A keyboard layout alone is insufficient.

3. Press **Win+Shift+T**. Hold the primary mouse button and drag tightly around the desired text, excluding nearby columns.

![Language — Installed OCR → Select — Win + Shift + T → Move box — Hold Shift](./assets/diagram.svg)

4. While dragging, hold **Shift** to move the entire box. Release **Shift** first to resume resizing or press **Esc** to cancel.

5. Release the mouse to recognize and copy. Paste with **Ctrl+V**. If punctuation or similar glyphs merge, enlarge the source and capture a narrower region.
