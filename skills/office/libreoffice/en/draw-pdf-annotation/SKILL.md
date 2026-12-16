---
name: libreoffice-draw-pdf-annotation
title: "Draw comments and visible PDF markup"
description: "Separate review comments in a drawing from annotations printed on the page."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "Comments", "PDF Annotations", "Callouts"]
sources:
  - title: "Comments"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/04050000.html"
  - title: "Line"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/05200000.html"
  - title: "PDF Export General"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/ref_pdf_export_general.html"
---

# Draw comments and visible PDF markup

Open the PDF in Draw and select its page. Use `Insert > Comment` or `⌘⌥C` (`Ctrl+Alt+C`) for a review note.

1. Type the comment and move its marker near the relevant object. Toggle `View > Comments` to show or hide notes.

2. For markup that must appear on the PDF page, use a callout, line or a translucent rectangle from the Drawing toolbar.

![Comment · Callout · PDF](./assets/draw-pdf-annotation.svg)

3. Set the stroke and fill independently. Transparent highlighting leaves underlying content readable and extractable.

4. Keep the ODG for discussion. Draw shapes export as page graphics. The **Comments as PDF annotations** option documented for Writer and Calc is not a Draw comment round trip.
