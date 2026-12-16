---
name: cinema-4d-cineware-after-effects
title: "Cineware tags, After Effects extraction and AEC files"
description: "Use a linked scene for editable 3D controls or export a composition that references rendered passes."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Cineware", "External Compositing Tag", "Render Tags", "Cinema 4D", "After Effects"]
sources:
  - title: "Cinema 4D 2026 · External Compositing Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/COMPOSITING3DTAG-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Scene · Cineware"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DDOC-DOCUMENT_GROUP_CINEWARE.html"
  - title: "Cinema 4D 2026 · Render Setting · Save"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DRENDERSETTINGS-RDATA_GROUP_SAVE.html"
  - title: "Cinema 4D 2026 · Compositing Tag · Add to Object Buffer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCOMPOSITING-COMPOSITINGTAG_GROUPOBJBUFFER.html"
  - title: "Cineware · The Cineware Effects Settings"
    url: "https://help.maxon.net/cw/en-us/Content/html/CINEWARE_ADOBE_AFTER_EFFECTS_EFFECT.html"
  - title: "Cineware · Working with composition files"
    url: "https://help.maxon.net/cw/en-us/Content/html/CINEWARE_ADOBE_AFTER_EFFECTS_COMPOSITION.html"
---

# Cineware tags, After Effects extraction and AEC files

Use a linked scene for editable 3D controls or export a composition that references rendered passes.

- In **Object Manager → Tags → Render Tags** add the **Cineware Tag** (External Compositing Tag) to tracked objects. Set Solid, Size and Anchor Point for an AE solid. Leave Solid off for a null in a composition export.

- For the linked route save with assets, import the .c4d into After Effects and place it in a composition. In Cineware use **Extract Cinema 4D Scene Data** for cameras, lights and tagged objects.

![Render Tags (Solid + Anchor) → Cinema 4D (.c4d · .aec) → After Effects (Camera + layers)](./assets/controls.svg)

- For supported object transforms select the object in Cineware and use **Create Null**. Edit the linked control and use **Save Scene** to write changes back. Reload the document in Cinema 4D to see the update.

- For a rendered handoff enable **Save → Compositing Project File → After Effects** and Include 3D Data. Render Multi-Pass sequences and import the .aec with the C4D importer. For classic Object Buffers match the Compositing tag’s buffer ID to the pass ID.
