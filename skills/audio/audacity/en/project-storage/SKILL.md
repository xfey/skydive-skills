---
name: audacity-project-storage
title: "AUP3 backups, undo history and compaction"
description: "Distinguish saving under a new name from making a backup and reclaim the storage held by undo data."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["AUP3", "Backup Project", "History", "Compacting project"]
sources:
  - title: "Audacity Manual · Managing Audacity Projects"
    url: "https://manual.audacityteam.org/man/audacity_projects.html"
  - title: "Audacity Manual · File Menu: Save Project"
    url: "https://manual.audacityteam.org/man/file_menu_save_project.html"
  - title: "Audacity Manual · History - Undo and Redo"
    url: "https://manual.audacityteam.org/man/undo_redo_and_history.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# AUP3 backups, undo history and compaction

An .aup3 project stores editable tracks, clips and labels. Audio export creates a listening copy without the project structure.

1. Use `File > Save Project > Save Project` **⌘S** (**Ctrl+S**) for the working file. Edits retain earlier audio blocks so that undo can reconstruct them.

2. `Save Project As` continues work in a new file. `File > Save Project > Backup Project` writes a separately named snapshot and keeps the original active.

3. Use a unique backup name. Reopening a saved project restores the saved edit state, without the undo sequence from the earlier session.

![Open project Live + undo blocks · Backup Project Independent .aup3 · Closed project Unused blocks freed](./assets/diagram.svg)

4. In `View > History`, inspect the space used by edits. Select a row to return to that state. Making a new edit from there drops the later redo steps.

5. Save and close the project for automatic compaction. Wait for it to finish before copying the closed .aup3. Hidden trim material still used by clips remains in the project.
