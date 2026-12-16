---
name: libreoffice-writer-frame-styles
title: "Frame styles and linked text flow"
description: "Reuse frame geometry and send overflow into another frame."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "Frame Styles", "Link Frames", "Overflow"]
sources:
  - title: "Inserting, Editing, and Linking Frames"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/guide/text_frame.html"
  - title: "Styles in Writer"
    url: "https://help.libreoffice.org/latest/en-US/text/swriter/01/05130000.html"
---

# Frame styles and linked text flow

Create a text frame via `Insert > Frame > Frame`. Click its border to work on the container or click inside to edit text.

1. With the border selected, double-click a **Frame Style** under `View > Styles`. Edit the style to share borders, spacing and wrap settings.

2. Give the first frame a fixed height. Automatic height can absorb more text before overflow becomes visible.

![Frame style · Fixed height · Linked frame](./assets/writer-frame-styles.svg)

3. Select the first frame, click **Link Frames** on the frame toolbar and click an empty destination frame.

4. Text reflows through the chain when edited. Breaking a link returns the overflow to the upstream frame, where it may be hidden.
