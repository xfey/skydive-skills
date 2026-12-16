---
name: kicad-netclass-directives
title: "Net class directives and schematic rule areas"
description: "Apply routing policy to a net, bus or region while preserving signal names."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Directive Labels", "Net Classes", "Rule Areas", "Class Priority"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Graphically assigning net classes in the schematic"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#netclass-directive"
  - title: "KiCad 9.0 · Schematic Editor · Assigning net classes with labels"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#label-netclass"
  - title: "KiCad 9.0 · Schematic Editor · Managing net classes in Schematic Setup"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#schematic-setup-netclasses"
  - title: "KiCad 8.0 · Schematic Editor · Graphically assigning net classes in the schematic"
    url: "https://docs.kicad.org/8.0/en/eeschema/eeschema.html#netclass-directive"
---

# Net class directives and schematic rule areas

In the Schematic Editor define a class in **File → Schematic Setup → Net Classes**, then choose **Place → Place Directive Labels**.

- **Net Class** assigns the selected class where the directive anchor touches a wire. A directive on a bus covers its members.

- **Label fields** can carry the same assignment. Edit an existing label with **E** and set its net class to keep name and class together.

![One net · Bus members · Area boundary](./assets/controls.svg)

- **Draw Rule Areas** in KiCad 9 encloses a set of connections. Attach the directive to the boundary to include wires, buses, labels and pins crossing or inside it.

- **Priority** resolves each property separately in 9.0 when classes overlap. In 8.0 keep assignments unambiguous because a net has one class.
