---
name: libreoffice-writer-pagination
title: "Paragraph breaks and widow control"
description: "Keep headings with text and set minimum lines around a break."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Text Flow", "Widows", "Orphans"]
sources:
  - title: "Text Flow"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/01/05030200.html"
  - title: "Inserting and Deleting Page Breaks"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/page_break.html"
---

# Paragraph breaks and widow control

Open `Format > Paragraph > Text Flow` for local settings or edit the paragraph style’s same tab for repeated use.

1. Insert a page break before the paragraph to start each occurrence on a new page. Attach a page style when the layout must change.

2. **Keep with next paragraph** binds a heading to the start of the following text. Applying it to many consecutive paragraphs can move a long block.

![Heading · Before break · After break](./assets/writer-pagination.svg)

3. Prevent splitting for a short paragraph that must stay together. Let long paragraphs split so they can flow onto another page.

4. For splittable paragraphs set minimum lines before and after a break. Two on each side prevents a single isolated line at either edge.
