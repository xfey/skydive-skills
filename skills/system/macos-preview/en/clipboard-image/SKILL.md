---
name: macos-preview-clipboard-image
title: "New from Clipboard and region copies"
description: "Turn a copied area or clipboard screenshot into an independent document."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["New from Clipboard", "Rectangular Selection", "Paste"]
sources:
  - title: "Annotate an image · Apple Support"
    url: "https://support.apple.com/guide/preview/annotate-an-image-prvw1501/mac"
  - title: "Select and copy text in a PDF · Apple Support"
    url: "https://support.apple.com/guide/preview/select-and-copy-text-in-a-pdf-prvw1020/mac"
  - title: "Convert image file types · Apple Support"
    url: "https://support.apple.com/guide/preview/convert-image-file-types-prvw1012/mac"
---

# New from Clipboard and region copies

Turn a copied area or clipboard screenshot into an independent document.

1. `File > New from Clipboard` (`⌘N`) creates an untitled document from compatible image or PDF data. A plain text selection alone cannot supply an image.

2. For part of a PDF use `Tools > Rectangular Selection`, drag over the area and press `⌘C`. **Text Selection** copies characters instead.

3. On an image, open the Markup toolbar (`⇧⌘A`), choose a selection tool and copy. Press `⌘N` to keep the source canvas untouched.

![Region · Drag  /  Copy · ⌘C  /  New · ⌘N](./assets/diagram.svg)

4. `⌘V` pastes into the current image. Drag the pasted object and resize it before clicking away to commit its position.

5. To skip a screenshot file, press `⌃⇧⌘4`, drag a screen region, then return to Preview and press `⌘N`. Use `⌃⇧⌘3` for the full screen.

6. Use `File > Export` → **PNG** for pixels with transparency. Choose PDF before adding markup if the annotations need to stay editable.
