---
name: raycast-paste-formats
title: "Edit copied text and extract words from images"
description: "Choose a stored format, strip styling once or extract searchable text from a screenshot."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Paste as…", "Edit Content", "OCR", "Paste as Plain Text"]
sources:
  - title: "Clipboard History · Raycast Manual"
    url: "https://manual.raycast.com/clipboard-history"
---

# Edit copied text and extract words from images

Choose a stored format, strip styling once or extract searchable text from a screenshot.

1. Run **Clipboard History**, select a text, link or color entry, and open `⌘K → Edit Content`. Change the value before pasting.

2. Choose **Paste as Plain Text** to drop styling once. **Paste as…** offers representations supplied by the source, such as HTML or RTF.

3. For a persistent preference turn on **Prefer pasting as plain text** in **Settings → Clipboard History**.

![Styled text → Paste as Plain Text · Screenshot → Copy Text from Image · QR code → Copy the encoded URL](./assets/diagram.svg)

4. Enable **Text Recognition** there to find copied images by words inside them. Use `⌘P → Images` to limit results to images.

5. On a screenshot choose `⌘K → Copy Text from Image`. The recognized text is ready for `⌘V` in an editor.

6. For an encoded URL choose **Copy Text from QR Code**. For a TIFF-only image use **Paste as PNG** when the destination expects PNG.
