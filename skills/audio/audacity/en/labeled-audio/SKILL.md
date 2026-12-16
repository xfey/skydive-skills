---
name: audacity-labeled-audio
title: "Labeled Audio edits across disjoint regions"
description: "Cut, copy or split the audio enclosed by several labels while excluding intervening gaps."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Labeled Audio", "Label Track", "Split"]
sources:
  - title: "Audacity Manual · Edit Menu: Labeled Audio"
    url: "https://manual.audacityteam.org/man/edit_menu_labeled_audio.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity Manual · Sync-Locked Track Groups"
    url: "https://manual.audacityteam.org/man/sync_locked_track_groups.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Labeled Audio edits across disjoint regions

The label-track selection determines which regions qualify. The audio-track selection determines which tracks receive the edit.

1. Drag across a label track, enclosing complete regions. Partially covered regions are ignored. Overlapping labels merge for the operation, while touching labels remain separate.

2. Include the target audio tracks in the selection. With only the label track selected, the commands can affect **all audio tracks** in the project.

3. Choose `Edit > Labeled Audio > Copy` **⌥⇧C** (**Alt+Shift+C**) to collect the enclosed audio. `Cut and leave gap` **⌥⇧X** (**Alt+Shift+X**) preserves later positions.

![Three labels A · B · C · Two fully enclosed A + B · Gaps after cut C stays put](./assets/diagram.svg)

4. `Cut` **⌥X** (**Alt+X**) and `Delete` **⌥K** (**Alt+K**) in this submenu close the gaps. Both shortcuts require `Full`. Use Sync-Lock to keep group labels aligned.

5. `Edit > Labeled Audio > Split` recognizes points as well as region edges. Its **⌥I** (**Alt+I**) shortcut requires `Full`. Ordinary **⌘I** (**Ctrl+I**) uses the edit selection boundaries.
