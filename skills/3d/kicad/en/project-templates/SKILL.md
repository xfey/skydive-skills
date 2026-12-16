---
name: kicad-project-templates
title: "Project templates, archives and version upgrades"
description: "Start with reusable settings and preserve a reopenable copy when moving from 8.0 to 9.0."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Project Manager", "Project Templates", "Archive Project", ".kicad_pro", "Standalone Mode"]
sources:
  - title: "KiCad 9.0 · Project Manager · Using templates"
    url: "https://docs.kicad.org/9.0/en/kicad/kicad.html#using_templates"
  - title: "KiCad 9.0 · Project Manager · Standalone mode"
    url: "https://docs.kicad.org/9.0/en/kicad/kicad.html#standalone_mode"
  - title: "KiCad 9.0 · Project Manager · Saving and loading project archives"
    url: "https://docs.kicad.org/9.0/en/kicad/kicad.html#project-archive"
  - title: "KiCad 9.0 · Project Manager · Migrating files from previous versions"
    url: "https://docs.kicad.org/9.0/en/kicad/kicad.html#migrating_files_from_previous_versions"
---

# Project templates, archives and version upgrades

In the Project Manager choose **File → New Project from Template**. Select a template to inspect its description and included board geometry before creating the project.

- **Template files** are copied into the new directory. Later edits to this project are independent of the source template. **⌘N** (**Ctrl+N** on Windows/Linux) starts a blank project.

- **Project mode** starts from `.kicad_pro`. Launch both editors here for cross-probing and forward annotation. Standalone editors lack this project connection.

![Template files · Project folder · ZIP archive](./assets/controls.svg)

- **File → Archive Project** collects supported project files into a ZIP. Include external models and custom libraries separately if they live outside the project tree.

- **File → Unarchive Project** restores into a chosen directory. Keep an untouched 8.0 copy before saving in 9.0 because older editors generally cannot read newer file formats.
