---
name: kicad-teardrops
title: "Teardrop sizing and connection filters"
description: "Control tapered copper at pad, via and track-width transitions."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Teardrops", "Curved Edges", "Pad Connections", "Track Width"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Adding teardrops in bulk"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#adding_teardrops_in_bulk"
  - title: "KiCad 9.0 · PCB Editor · Adding teardrops to individual objects"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#adding_teardrops_to_individual_objects"
  - title: "KiCad 9.0 · PCB Editor · Other details about teardrops"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#other_details_about_teardrops"
---

# Teardrop sizing and connection filters

Open **Edit → Edit Teardrops** in the PCB Editor. Choose PTH pads, SMD pads, vias or track-to-track joints and narrow the filter before adding or removing features.

- **Best length and width** are percentages of the smaller attachment dimension. Absolute maxima cap each value. The track-width threshold skips already-wide connections.

- **Curved edges** round the taper. Allowing two track segments lets the taper extend past a short first segment.

![Straight joint · Linear taper · Curved taper](./assets/controls.svg)

- **Prefer zone connection** can suppress a teardrop when the pad already joins a zone. Override a single pad under **Pad Properties → Connections**.

- **B** refills teardrops alongside zones. Inspect narrow gaps after filling because nearby copper can clip the generated taper.
