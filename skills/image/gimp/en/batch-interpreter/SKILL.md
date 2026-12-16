---
name: gimp-batch-interpreter
title: "Batch interpreter discovery and dry runs"
description: "Verify a batch expression interactively and select its interpreter explicitly."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Procedure Browser", "Script-Fu", "Batch mode", "plug-in-script-fu-eval", "Output"]
sources:
  - title: "GIMP 3.0 — The Procedure Browser"
    url: "https://docs.gimp.org/3.0/en/plug-in-dbbrowser.html"
  - title: "GIMP 3.0 — The “Script-Fu” Submenu"
    url: "https://docs.gimp.org/3.0/en/gimp-filters-script-fu.html"
  - title: "GIMP - gimp Man Page"
    url: "https://www.gimp.org/man/gimp.html"
---

# Batch interpreter discovery and dry runs

Batch mode executes commands without an interactive editing window. The procedure browser identifies the interpreters installed in this build.

`Help > Procedure Browser`

1. Search for **plug-in-script-fu-eval** and inspect its description. Use the exact procedure identifier for Scheme batch evaluation.
2. Open `Filters > Development > Script-Fu > Script-Fu Console` and test `(gimp-version)` before passing it to a new process.
3. In a terminal use the installed GIMP executable followed by `-n -i --batch-interpreter=plug-in-script-fu-eval -b "(gimp-version)" --quit`.

![Interpreter · Test call · Batch inputs](./assets/diagram.svg)

4. Here **-n** creates a separate instance, **-i** suppresses the interface and **-b** supplies one expression. The example evaluates a version query without writing files.
5. For a repeated operation inspect its noninteractive arguments first. Supply explicit input and output paths per file and check process errors before expanding the batch.
