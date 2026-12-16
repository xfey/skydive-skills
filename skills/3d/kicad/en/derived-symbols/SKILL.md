---
name: kicad-derived-symbols
title: "Derived symbols and footprint filters"
description: "Share graphics and pins across variants while overriding part-specific fields."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Symbol Editor", "Derived Symbol", "Base Symbol", "Footprint Filters", "Symbol Fields"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Creating a new symbol"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#creating_a_new_symbol"
  - title: "KiCad 9.0 · Schematic Editor · Symbol Name and Keywords"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#symbol_name_and_keywords"
  - title: "KiCad 9.0 · Schematic Editor · Footprint Filters"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#footprint-filters"
---

# Derived symbols and footprint filters

In the Symbol Editor choose **New Symbol** and set **Derived from** to a base symbol in the same library. Give the variant a unique name.

- **Inherited geometry** includes pins and body graphics. The derived entry appears in italics. Edit its parent to change that geometry for every variant.

- **Fields** such as value, datasheet and footprint can differ by variant. Override only the properties that distinguish it.

![Base symbol · Inheritance · Variant fields](./assets/controls.svg)

- **Footprint Filters** accept wildcard patterns such as `SOIC-8*` to narrow the chooser. The footprint field itself stores a specific library identifier.

- **Duplicate** the base to make an independent symbol if pin numbering must change. A derived symbol cannot carry a different pin map.
