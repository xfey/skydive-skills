---
name: kicad-multi-unit-symbols
title: "Multi-unit symbols and synchronized pins"
description: "Separate package sections, shared graphics and alternate representations."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Symbol Editor", "Multi-unit Symbol", "Synchronized Pins Mode", "De Morgan", "Units"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Symbol Units and Alternate Body Styles"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#symbol-units-and-body-styles"
  - title: "KiCad 9.0 · Schematic Editor · Defining Pins for Multiple Units and Alternate Symbolic Representations"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#synchronized-pin-edit-mode"
  - title: "KiCad 9.0 · Schematic Editor · Editing Symbol Properties"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#symbol-properties"
---

# Multi-unit symbols and synchronized pins

In the Symbol Editor set the unit count in **Symbol Properties**. Use the top unit selector to edit one unit at a time.

- **Interchangeable units** suit repeated functions. Clear **All units are interchangeable** when units perform different functions or have different pin layouts.

- **Synchronized Pins Mode** edits corresponding pins together. Assign the actual package numbers for each unit. Disable synchronization before adding unit-specific pins.

![Units A and B · Synchronized pins · One package](./assets/controls.svg)

- **Common to all units** repeats a graphic or shared pin across units. Use it for the same physical terminal only when its number really is shared.

- **Alternate body style** adds a second representation of a unit. It leaves the physical package and pin mapping intact.
