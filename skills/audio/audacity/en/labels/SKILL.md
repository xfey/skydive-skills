---
name: audacity-labels
title: "Point labels, regions and text interchange"
description: "Place markers while stopped or playing, adjust their bounds and exchange label timings as text."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Label Track", "Label Editor", "Export Labels", "TXT"]
sources:
  - title: "Audacity Manual · Label Tracks"
    url: "https://manual.audacityteam.org/man/label_tracks.html"
  - title: "Audacity Manual · Label Editor"
    url: "https://manual.audacityteam.org/man/labels_editor.html"
  - title: "Audacity Manual · Edit Menu: Labels"
    url: "https://manual.audacityteam.org/man/edit_menu_labels.html"
  - title: "Audacity Manual · File Menu: Export Other"
    url: "https://manual.audacityteam.org/man/file_menu_export_other.html"
  - title: "Audacity Manual · File Menu: Import"
    url: "https://manual.audacityteam.org/man/file_menu_import.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Point labels, regions and text interchange

A point stores one instant. A region stores two edges and recalls the interval when you click its text.

1. Click a position or drag a range, then use `Edit > Labels > Add Label at Selection` **⌘B** (**Ctrl+B**). Type the label and press Enter.

2. During playback or recording press **⌘.** (**Ctrl+M**) for `Add Label at Playback Position`. It captures the moving head even when the edit cursor is elsewhere.

3. Drag a point’s chevron to expand it to a region. Shift-drag a boundary handle to move the label without changing its length.

![Point A 2 → 2 s · Region B 4 → 7 s · TXT rows Start · end · text](./assets/diagram.svg)

4. Open `Edit > Labels > Label Editor` to edit text and numeric boundaries in a table. Matching start and end times define a point.

5. `File > Export Other > Export Labels` writes all label tracks to TXT. Each basic row is start seconds, end seconds and text separated by tabs. Reload with `File > Import > Labels`.
