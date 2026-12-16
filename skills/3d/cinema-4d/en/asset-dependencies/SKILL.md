---
name: cinema-4d-asset-dependencies
title: "Asset Browser, missing paths and project packaging"
description: "Find reusable assets in databases and collect the external files referenced by a scene."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Project Asset Inspector", "Asset Browser", "Relink Assets", "Project folder"]
sources:
  - title: "Cinema 4D 2026 · The Asset Browser"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/79839.html"
  - title: "Cinema 4D 2026 · The Project Asset Inspector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/68600.html"
  - title: "Cinema 4D 2026 · Cinema 4D (Save Project) · Save Project Including Assets"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FC4DEXPORT-FC4DEXPORTFILTER_EXPORT_SAVEPROJECTWITHASSETS.html"
---

# Asset Browser, missing paths and project packaging

Find reusable assets in databases and collect the external files referenced by a scene.

- Open **⇧C → Asset Browser**. Scope a search by database, category and asset type. Drag a material to its target or insert an object into the active document.

- Open **Project Asset Inspector** through Commander. Sort by **Status**. A red X marks an unresolved link. Use **Scene Element** and the parameter path to distinguish repeated filenames.

![Asset Browser (Database) → Relink Assets (Path → File) → Project folder (.c4d + tex)](./assets/controls.svg)

- Select missing rows and choose **Assets → Relink Assets**. Point to the containing directory. A relative file in the project’s tex folder travels with that folder.

- Use **File → Save Project with Assets** in a new directory. Enable **Copy File Assets to Texture Folder** to collect referenced file assets under tex. Missing files must be relinked before collection.
