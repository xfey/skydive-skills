---
name: kicad-vrml-export
title: "VRML scale and portable model references"
description: "Export board appearance and collect referenced WRL files into a movable folder."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "VRML", ".wrl", "Relative Paths", "3D Export"]
sources:
  - title: "KiCad 9.0 · PCB Editor · VRML exporter"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#vrml-exporter"
  - title: "KiCad 9.0 · PCB Editor · 3D models"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#footprint-3d-models"
---

# VRML scale and portable model references

Use **File → Export → VRML** in the PCB Editor. The `.wrl` scene includes the board and available VRML footprint models.

- **Units** sets scene scale. Choose the receiving viewer’s convention, then compare a known board dimension after importing.

- **Origin** controls the scene reference. Use a user-defined point when matching another model’s coordinate frame.

![Scene datum · VRML assembly · Relative assets](./assets/controls.svg)

- **Copy 3D model files** collects external models in a subdirectory. Enable relative paths so the board file can resolve them after relocation.

- **DNP and unspecified filters** govern inclusion. Transfer the board WRL and its model directory together, preserving their relative names.
