---
name: libreoffice-writer-page-styles
title: "Page styles and orientation breaks"
description: "Isolate landscape pages and define which layout follows a page break."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Page Styles", "Manual Break", "Landscape"]
sources:
  - title: "Creating and Applying Page Styles"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/pagestyles.html"
  - title: "Changing Page Orientation (Landscape or Portrait)"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/pageorientation.html"
---

# Page styles and orientation breaks

Open `View > Styles > Page Styles`. A page style governs margins, orientation, columns and header areas across a run of pages.

1. Double-clicking a style can change the entire run. To start a separate run put the caret before its first paragraph.

2. Choose `Insert > More Breaks > Manual Break`, select a page break and choose **Landscape** in the style list.

![Default · Styled break · Styled break](./assets/writer-page-styles.svg)

3. Insert another styled break with **Default Page Style** to end the landscape run. A plain `⌘Return` (`Ctrl+Enter`) break has no explicit style override.

4. For a single opening page, edit **First Page** and set its next style to the body page style. A style that follows itself continues automatically.
