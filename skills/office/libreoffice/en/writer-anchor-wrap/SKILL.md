---
name: libreoffice-writer-anchor-wrap
title: "Object anchors and text wrapping"
description: "Choose what moves an image and how surrounding lines clear it."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Anchor", "Wrap", "Contour"]
sources:
  - title: "Positioning Objects"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/anchor_object.html"
  - title: "Wrapping Text Around Objects"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/wrap.html"
---

# Object anchors and text wrapping

Select an image in Writer. Its **Anchor** and **Wrap** context menus control two independent relationships.

1. **As Character** occupies a position in the text line. Adjust vertical alignment relative to the baseline if the line grows too tall.

2. Anchor to a character or paragraph for a floating image that follows the associated text. Drag the anchor marker to retarget it.

![Inline · Floating · Wrap](./assets/writer-anchor-wrap.svg)

3. Set wrapping on one side, both sides or through the object. Through permits overlap and can obscure underlying text.

4. In image properties set distances to the surrounding text. Enable contour wrapping to follow an outline instead of the bounding rectangle.
