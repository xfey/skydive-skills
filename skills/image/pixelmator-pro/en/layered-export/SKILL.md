---
name: pixelmator-pro-layered-export
title: "PSD, SVG and PDF export fidelity"
description: "Choose between editable layers, vector geometry and a flattened appearance with appropriate profile handling."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["PSD", "SVG", "PDF", "Color Profile"]
sources:
  - title: "Export photos, videos, and documents in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pixa7f02d291/mac"
  - title: "Change the color profile of an image in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pixb20fc44a5/mac"
  - title: "Export and share images"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/export-and-share-images"
---

# PSD, SVG and PDF export fidelity

1. Save a layered `.pxd` master. Choose `File > Export` (⌘E), set the destination and open Format. Export writes a separate deliverable.

2. Choose **Photoshop Document** (`.psd`) for layer exchange. **Optimize for Apple pro apps** can rasterize shapes, effects or adjustments. Leave it off when native layer structure matters.

3. For a required RGB space, match a copy using `Image > Color Profile` (⇧⌘K) before export if the format lacks a profile selector. Assigning a tag alone can alter appearance.

![PSD layers / SVG paths / Flattened PDF](./assets/diagram.svg)

4. Choose **SVG** for scalable paths. Use `Format > Convert to Shape` on duplicate text when the recipient lacks the font. Embedded pixel content still has a fixed resolution.

5. For **PDF**, choose Size and Color Profile. Enable **Flatten layers** for a single bitmap or leave it off for vector-capable output. Check any complex effects in the receiving viewer.

6. For print, toggle soft proof with `⌘Y` against the destination profile. Proofing previews a conversion. The exported file’s profile determines the delivered color interpretation.
