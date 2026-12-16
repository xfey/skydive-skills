---
name: acrobat-alt-text-language
title: "Figure alternate text and reading languages"
description: "Supply meaningful figure descriptions and override document language for selected passages."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Alternate text", "Language", "Figure", "Screen reader"]
sources:
  - title: "Edit document structure with the Content and Tags panels (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/editing-document-structure-content-tags.html"
  - title: "Create and verify PDF accessibility (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/create-verify-pdf-accessibility.html"
  - title: "Reading Order tool for PDFs (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/touch-reading-order-tool-pdfs.html"
---

# Figure alternate text and reading languages

Supply meaningful figure descriptions and override document language for selected passages.

1. Press `⌘D` (Windows `Ctrl+D`) and choose **Advanced > Reading Options > Language**. Set the dominant language so assistive software can select pronunciation. Changing language leaves page text unchanged.

2. For a language change select the passage, find its tag in **Accessibility tags** and open **Properties > Language**. Apply a specific language to a paragraph or Span covering only the alternate passage.

![Document → en-US · Span → zh-CN · Figure → Alternate text](./assets/alt-text-language.svg)

3. Choose `All tools > Prepare for accessibility > Add alternate text`. In **Set Alternate Text** step through figures. Describe the point of a chart, including units and trend, without repeating the adjacent caption. Select **Save & Close**.

4. If a figure is missing, open **Fix reading order**, select the artwork and tag it **Figure**. Right-click the region > **Edit Alternate Text**. Mark ornaments as artifacts instead of assigning filler descriptions.
