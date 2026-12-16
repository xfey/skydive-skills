---
name: inkscape-trace-single
title: "Single scan threshold and edge detection"
description: "Extract a silhouette or edge bands from a selected bitmap."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Trace Bitmap", "Single scan", "Brightness cutoff", "Edge detection", "Color quantization"]
sources:
  - title: "Inkscape · Guide · Tracing an Image"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/tracing-an-image.html"
  - title: "Inkscape · 1.4.2 source · tracedialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/tracedialog.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Single scan threshold and edge detection

Extract a silhouette or edge bands from a selected bitmap.

1. Select an image and open **Path → Trace Bitmap** (**⇧⌥B**, **Shift+Alt+B**). In **Single scan** choose **Brightness cutoff**. Start around 0.45 and raise the threshold to include lighter pixels.

2. Use **Edge detection** for changes in contrast. Adjust edge threshold to suppress weak transitions. The traced edge can form a band with two boundaries.

![Single scan threshold and edge detection · Bitmap · Brightness cutoff · Edge detection](./assets/controls.svg)

3. **Color quantization** reduces colors before producing a single scan. **Autotrace** uses a different fitting engine with error and filtering controls.

4. Use **Update preview**, then **Apply**. Move the new path aside with **S** to expose the original bitmap beneath it.
