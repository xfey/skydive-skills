---
name: gimp-xcf-export
title: "XCF masters and repeat exports"
description: "Keep layers, paths and effects editable while updating separate delivery files."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Save As", "XCF", "Save a Copy", "Export As", "Overwrite"]
sources:
  - title: "GIMP 3.0 — Save"
    url: "https://docs.gimp.org/3.0/en/gimp-file-save.html"
  - title: "GIMP 3.0 — Export As…"
    url: "https://docs.gimp.org/3.0/en/gimp-file-export-as.html"
  - title: "GIMP 3.0 — Export… and Overwrite…"
    url: "https://docs.gimp.org/3.0/en/gimp-file-export.html"
---

# XCF masters and repeat exports

Save tracks an XCF project. Export tracks a separate rendered or interchange destination.

`File > Save As` · **Cmd+Shift+S** (Windows/Linux **Ctrl+Shift+S**)

1. Name the working file with **.xcf**. Use **Cmd+S** (Windows/Linux **Ctrl+S**) to record subsequent edits including compatible 3.0 effects.
2. Use `File > Save a Copy` for another XCF without changing the current project name. Older 2.10 builds may reject 3.0-only features.
3. Open `File > Export As` with **Cmd+Shift+E** (Windows/Linux **Ctrl+Shift+E**) and type an extension such as .png or .tif.

![Editable XCF · Export branch · Output file](./assets/diagram.svg)

4. Choose format options after confirming the file name. Explicit file-type selection can override automatic extension detection.
5. **Cmd+E** (Windows/Linux **Ctrl+E**) repeats the current export. Check the File menu destination since an imported file can offer Overwrite. Save XCF separately.
