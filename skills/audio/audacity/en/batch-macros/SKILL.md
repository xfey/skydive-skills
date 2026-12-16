---
name: audacity-batch-macros
title: "Macro Manager and batch file processing"
description: "Build an ordered effects chain, save its parameters and export successive folders of source files."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Macro Manager", "Apply macro to files", "Macro output"]
sources:
  - title: "Audacity Manual · Macros"
    url: "https://manual.audacityteam.org/man/macros.html"
  - title: "Audacity Manual · Tools Menu: Apply Macro"
    url: "https://manual.audacityteam.org/man/tools_menu_apply_macro.html"
  - title: "Audacity Manual · Directories Preferences"
    url: "https://manual.audacityteam.org/man/directories_preferences.html"
  - title: "Audacity Manual · Tools Menu"
    url: "https://manual.audacityteam.org/man/tools_menu.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Macro Manager and batch file processing

A project macro works on the current selection. File mode opens each chosen source separately and needs an export step for lasting output.

1. Open `Tools > Macro Manager`, click `New` and name the macro. Select an insertion point in the step list and click `Insert`.

2. Insert processors in signal order, for example `Filter Curve EQ` before `Compressor`. Edit each step’s parameters explicitly. Move the output step after all processing.

3. For file processing add `Export as WAV` or `Export as MP3` before the end marker. Save the macro. A named entry under `Tools > Apply Macro` runs on the project.

![Files One folder per batch · Macro Manager EQ → compression · Export as WAV macro-output/](./assets/diagram.svg)

4. In `Preferences > Directories > Macro output` (**⌘,** or **Ctrl+P**), choose a parent directory. Audacity creates a `macro-output` subfolder there.

5. From an empty project select the macro and click `Files` under `Apply Macro to`. Select a batch from one folder at a time. Change the output parent between folders with duplicate source names.
