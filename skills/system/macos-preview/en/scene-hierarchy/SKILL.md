---
name: macos-preview-scene-hierarchy
title: "Object hierarchy, grouping and visibility"
description: "Control parentage, references and annotation positions in macOS 27 USD scenes."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS 27"
category: system
lang: en
os: [macos]
tags: ["Object Hierarchy", "Deactivate", "File Reference Root"]
sources:
  - title: "Edit a 3D file · Apple Support"
    url: "https://support.apple.com/guide/preview/edit-a-3d-file-prvw9zyuz8m/mac"
  - title: "View 3D files · Apple Support"
    url: "https://support.apple.com/guide/preview/view-3d-files-prvw11474/mac"
---

# Object hierarchy, grouping and visibility

Control parentage, references and annotation positions in macOS 27 USD scenes.

1. `View > Object Hierarchy` lists scene elements called prims. Use `⌘`-click for multiple prims, `⇧`-click for a range or `⌥`-click in the viewport for part of a group.

2. `⌃`-click the selection and choose **New Group with Selection**. Drag a prim onto a transform or scope to reparent it, or between siblings to reorder it.

3. `Tools > Add to Scene` adds a child under a selected transform or scope. Selecting geometry adds a sibling. **File Reference Root** marks the default target of references with a star.

![Hierarchy · Parent  /  Hide · Still loaded  /  Deactivate · Subtree](./assets/diagram.svg)

4. In `Tools > Show Object Properties` clear **Visible** to stop drawing a prim while keeping it loaded.

5. `⌃`-click → **Deactivate** unloads the entire branch without deleting it from the file. References such as material bindings can lose their target.

6. To attach a note to a surface, click `Markup > Annotate`, enter text and drag the icon onto an object. `View > Notes` lists annotations and lets the camera frame them.
