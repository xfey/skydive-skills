---
name: gimp-script-fu-console
title: "Script-Fu Console and procedure arguments"
description: "Test Scheme expressions and insert procedure signatures from the browser."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Script-Fu Console", "Scheme", "Procedure Browser", "PDB", "Output"]
sources:
  - title: "GIMP 3.0 — The “Script-Fu” Submenu"
    url: "https://docs.gimp.org/3.0/en/gimp-filters-script-fu.html"
  - title: "GIMP 3.0 — The Procedure Browser"
    url: "https://docs.gimp.org/3.0/en/plug-in-dbbrowser.html"
---

# Script-Fu Console and procedure arguments

The console evaluates complete Scheme expressions. The browser supplies procedure names and argument order for the installed version.

`Filters > Development > Script-Fu > Script-Fu Console`

1. Enter `(+ 2 3)` and press **Enter**. The result is **5**. In Scheme the operator precedes its arguments.
2. Click **Browse** and search for **gimp-version**. Review the return value and confirm that the procedure takes no arguments.
3. Click **Apply** to insert the call. Run `(gimp-version)` and inspect the result in the output pane.

![Expression · Procedure · Return value](./assets/diagram.svg)

4. For procedures with arguments replace the inserted placeholders with values of the listed types. Quote strings and balance parentheses.
5. Save the transcript before clearing it. For 2.10 examples recheck signatures in `Help > Procedure Browser` because the 3.0 API changed.
