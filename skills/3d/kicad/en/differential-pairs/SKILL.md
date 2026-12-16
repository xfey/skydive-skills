---
name: kicad-differential-pairs
title: "Differential pair naming, gap and transitions"
description: "Route paired signals from matched net suffixes and separate coupled gap from clearance."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Route Differential Pair", "Pair Gap", "Via Gap", "Uncoupled Length"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Routing differential pairs"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#routing-differential-pairs"
  - title: "KiCad 9.0 · PCB Editor · Net Classes"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board-setup-net-classes"
  - title: "KiCad 9.0 · PCB Editor · Constraint Clauses"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#constraint_clauses"
---

# Differential pair naming, gap and transitions

Press **6** for **Route → Route Differential Pair** in the PCB Editor. Start on either member’s pad, via or open track end.

- **Pair names** share a base and use `+` / `-` or `P` / `N`. Thus `CLK_P` matches `CLK_N`, while `CLK+` and `CLK_N` do not pair.

- **Net Classes** defines individual trace width, pair gap and via gap. Edge-to-edge gap plus one trace width gives center spacing for equal-width traces.

![Paired traces · Edge gap · Via pair](./assets/controls.svg)

- **V** transitions both members with paired vias. Leave room for the pair to fan out and recouple. The router may separate traces near obstacles.

- **Custom Rules** uses `diff_pair_gap` for coupled spacing and `diff_pair_uncoupled` for the maximum uncoupled run. Ordinary clearance also limits other nearby copper.
