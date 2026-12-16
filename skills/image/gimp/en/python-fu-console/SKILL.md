---
name: gimp-python-fu-console
title: "Python-Fu Console and open image objects"
description: "Inspect images and procedure calls using GIMP 3’s Python bindings."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Python Console", "Python-Fu", "Python 3", "Gimp.get_images", "PDB"]
sources:
  - title: "GIMP 3.0 — The “Python-Fu” Submenu"
    url: "https://docs.gimp.org/3.0/en/gimp-filters-python-fu.html"
  - title: "GIMP 3.0 — A Python plug-in writing Tutorial"
    url: "https://docs.gimp.org/3.0/en/gimp-using-python-plug-in-tutorial.html"
  - title: "Gimp.get_images"
    url: "https://developer.gimp.org/api/3.0/libgimp/func.get_images.html"
---

# Python-Fu Console and open image objects

The Python console runs inside GIMP with the Gimp namespace available. Availability depends on the Python plug-in package.

`Filters > Development > Python-Fu > Python Console`

1. Enter `Gimp.version()` at the prompt. Use Python 3 syntax in GIMP 3.0. Old 2.10 gimpfu examples require porting.
2. Run `images = Gimp.get_images()` and then `len(images)`. An empty list means no image is currently open.
3. Enter `[im.get_name() for im in images]` to list names without relying on window order or modifying files.

![Python prompt · Open images · Name list](./assets/diagram.svg)

4. Click **Browse**, inspect a procedure and use **Apply** to insert the generated Python call. Replace placeholders with the required objects.
5. Save the console transcript for reference. The prompts and printed results in that file must be removed before reusing statements in a script.
