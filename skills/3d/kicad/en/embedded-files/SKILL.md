---
name: kicad-embedded-files
title: "Embedded fonts, documents and models"
description: "Choose which design file owns a portable copy of an external resource in KiCad 9."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Embedded Files", "Embed Fonts", "kicad-embed", "3D Models"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Embedding files"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#sch-embedding-files"
  - title: "KiCad 9.0 · PCB Editor · Embedding files"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#pcb-embedding-files"
  - title: "KiCad 9.0 · PCB Editor · Embedding files in footprints"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#fp-embedding-files"
---

# Embedded fonts, documents and models

Open **Embedded Files** in **File → Schematic Setup** or **File → Board Setup**. Add a file to store its contents inside that document.

- **Embedded reference** begins with `kicad-embed://`. Copy the generated reference into a compatible model, datasheet or drawing sheet field in the same document.

- **Footprint or symbol scope** limits a resource to that library item. Embed a shared model in the board when several placed footprints need to reference it.

![External file · Embedded copy · Local reference](./assets/controls.svg)

- **Embed fonts** includes used fonts for editing on systems without them installed. A stored model is a snapshot, so later external changes require replacing the copy.

- **KiCad 8** uses external dependencies. Keep them together using project-relative paths such as `${KIPRJMOD}/models`.
