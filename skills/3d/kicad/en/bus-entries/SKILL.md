---
name: kicad-bus-entries
title: "Vector buses, group buses and wire entries"
description: "Break named members out of a bus and reuse signal groups through aliases."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Bus Entry", "Unfold from Bus", "Vector Bus", "Bus Alias"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Bus members"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#bus-members"
  - title: "KiCad 9.0 · Schematic Editor · Bus unfolding"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#bus-unfolding"
  - title: "KiCad 9.0 · Schematic Editor · Bus aliases"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#bus-aliases"
---

# Vector buses, group buses and wire entries

In the Schematic Editor use **B** for **Place → Draw Buses**. Attach a label with **L** to define the members.

- **Vectors** use two dots. `D[0..3]` expands to `D0` through `D3`. A named group `IO{EN D[0..3]}` yields `IO.EN` and `IO.D0` through `IO.D3`.

- **C** over the bus opens **Unfold from Bus**. Pick a member, place its diagonal entry, then position the wire and member label.

![Bus D[0..3] · Entry Z · D0 and D1](./assets/controls.svg)

- **Z** places just a wire-to-bus entry. Draw the branch with **W** and label it with its exact member name. Entry order has no electrical meaning.

- **File → Schematic Setup → Bus Alias Definitions** stores member lists. Reference an alias inside braces, as in `{DATA}`, to expand the list.
