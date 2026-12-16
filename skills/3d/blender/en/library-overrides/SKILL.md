---
name: blender-library-overrides
title: "Library Overrides, local edits and hierarchy resync"
description: "Override linked properties selectively and distinguish resetting local changes from resyncing source relationships."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Link", "Library Override", "Resync", "Collections"]
sources:
  - title: "Blender 4.5 · Link & Append"
    url: "https://docs.blender.org/manual/en/4.5/files/linked_libraries/link_append.html"
  - title: "Blender 4.5 · Library Overrides"
    url: "https://docs.blender.org/manual/en/4.5/files/linked_libraries/library_overrides.html"
---

# Library Overrides, local edits and hierarchy resync

A library override keeps its source reference while storing supported edits locally. Append creates a local copy independent of those updates.

- Choose **File → Link**, enter a blend-file and select a root **Collection**. Linking the complete hierarchy keeps related rig and mesh dependencies together.

- In Object Mode select the linked instance and use **Object → Library Override → Make** or **F3 → Make Library Override**. In the Outliner use the collection’s **Library Override** context menu.

- In the Outliner choose **Selected & Content** when child data must be editable. Dependencies created only to maintain relationships may remain non-editable.

![Two kinds of update](./assets/controls.svg)

- Use **Library Override → Reset** to revert local values while retaining the override. **Clear** can return data to linked status when dependencies allow.

- Hierarchy changes normally resync when reopening the file. For stale relationships use **Outliner → Library Override → Troubleshoot → Resync**. Removing a source item can also remove its local override.
