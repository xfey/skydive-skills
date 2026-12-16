---
name: pages-print-setup
title: "Custom paper, print scaling and booklet limits"
description: "Separate page dimensions and facing pages from sheet scaling, imposition and crop marks."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Page Setup", "Print", "Booklet", "Scale", "Crop marks"]
sources:
  - title: "Set paper size and orientation in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/set-paper-size-and-orientation-tan249e04269/15.2/mac/1.0"
  - title: "Print a document or envelope in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/print-a-document-or-envelope-tan0b239532d/14.4/mac/1.0"
  - title: "Set up facing pages in Pages documents on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/set-up-facing-pages-tan026e4c95a/16.0/mac/1.0"
---

# Custom paper, print scaling and booklet limits

Separate page dimensions and facing pages from sheet scaling, imposition and crop marks.

1. Choose `File > Page Setup` (⇧⌘P), then `Paper Size > Manage Custom Sizes`. Click +, name the size and enter width, height and printer margins. The custom size becomes available in **Document**.

2. Use `File > Print` (⌘P) and choose the printer. Select **Range** for consecutive pages or **Selection** to check individual pages in the print sidebar.

3. Check **Paper Handling** for scaling to the destination sheet. Where the driver offers scale, 100% preserves actual size. Content outside the printable area can clip unless the printer supports borderless output.

![Page setup — Finished dimensions · Spread — Reading order · Booklet — Outer sheet pair](./assets/diagram.svg)

4. **Facing Pages** displays reading spreads. Booklet imposition rearranges pages for folding, pairing 8 with 1 on the outside of an eight-page booklet. Use a booklet option in **Layout** if offered, or impose the exported PDF separately.

5. Duplex and binding options depend on the printer. Pages’ PDF export has no dedicated bleed or crop-mark controls. For trimmed work allow extra artwork beyond the trim edge and add production marks in a prepress tool.
