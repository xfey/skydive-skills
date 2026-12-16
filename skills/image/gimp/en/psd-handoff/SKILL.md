---
name: gimp-psd-handoff
title: "PSD layer handoff and clipping paths"
description: "Prepare a layered exchange copy and choose which features to render before export."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["PSD", "Named layers", "Clipping path", "Composite", "Output"]
sources:
  - title: "GIMP 3.0 — Export As…"
    url: "https://docs.gimp.org/3.0/en/gimp-file-export-as.html"
  - title: "GIMP - GIMP 3.0 Release Notes"
    url: "https://www.gimp.org/release-notes/gimp-3.0.html"
  - title: "gimp/plug-ins/file-psd/psd-export.c at GIMP_3_0_0 · GNOME/gimp · GitHub"
    url: "https://github.com/GNOME/gimp/blob/GIMP_3_0_0/plug-ins/file-psd/psd-export.c"
---

# PSD layer handoff and clipping paths

PSD and XCF use different editing models. A visually matching composite can still contain different editable data.

`File > Export As` · **Cmd+Shift+E** (Windows/Linux **Ctrl+Shift+E**)

1. Save XCF first. Duplicate the image and enter a **.psd** destination after preparing the exchange layers.
2. Retain simple named layers and masks. On the copy render unsupported GEGL effects or complex groups whose appearance depends on GIMP blending.
3. For a clipping path prepare a closed contour in Paths. Enable clipping path assignment and choose the intended path by name.

![Named layers · Clipping path · Composite](./assets/diagram.svg)

4. For a CMYK handoff select the agreed soft-proof profile before exporting and review the PSD color and metadata options.
5. Reopen the copy and compare masks, text, blend results and transparency against a flattened reference. Keep the XCF for editable type and fx.
