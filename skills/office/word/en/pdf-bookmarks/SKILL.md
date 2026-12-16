---
name: word-pdf-bookmarks
title: "PDF export with heading bookmarks and structure tags"
description: "Choose a PDF conversion route, export a heading outline and control whether revision markup appears."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["PDF", "Create bookmarks using", "Headings", "Document structure tags"]
sources:
  - title: "Save or convert to PDF or XPS in Office Desktop apps | Microsoft Support"
    url: "https://support.microsoft.com/en-us/office/collab-files/save-or-convert-to-pdf-or-xps-in-office-desktop-apps"
  - title: "WebAIM: PDF Accessibility - Converting Documents to PDF"
    url: "https://webaim.org/techniques/acrobat/converting"
---

# PDF export with heading bookmarks and structure tags

PDF **bookmarks** populate the reader’s navigation panel. **Structure tags** expose reading order and semantic roles to assistive software.

1. Apply Heading 1–3 with `⌘⌥1/2/3` (`Ctrl+Alt+1/2/3`). Check the hierarchy in `View > Navigation Pane` and update fields with `⌘A` (`Ctrl+A`), then `F9`.

2. Mac `File > Save As > PDF` offers **Best for electronic distribution and accessibility** via Microsoft’s online service. **Best for printing** can lose hyperlinks. Mac lacks the Windows bookmark-source selector.

![PDF options and their destinations](./assets/pdf-bookmarks.svg)

3. On Windows use `File > Export > Create PDF/XPS > Options`. Enable **Create bookmarks using** and choose **Headings** for an outline or **Word bookmarks** for named targets. Keep **Document structure tags for accessibility** enabled.

4. Under **Publish what** select **Document** or **Document showing markup**. Open the exported PDF’s Bookmarks panel to distinguish actual outline entries from clickable links on a contents page.
