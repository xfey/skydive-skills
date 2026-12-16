---
name: kicad-custom-rules
title: "Custom rule syntax and evaluation order"
description: "Write scoped .kicad_dru constraints and test which rule wins."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Custom Rules", ".kicad_dru", "track_width", "Check Rule Syntax"]
sources:
  - title: "KiCad 9.0 · PCB Editor · The Custom Rules editor"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#the_custom_rules_editor"
  - title: "KiCad 9.0 · PCB Editor · Custom rule syntax"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#custom_rule_syntax"
  - title: "KiCad 9.0 · PCB Editor · Constraint Clauses"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#constraint_clauses"
---

# Custom rule syntax and evaluation order

In **File → Board Setup → Design Rules → Custom Rules** edit the project’s `.kicad_dru` file. Start it with `(version 1)` once.

- **Rule** example for a named class — `(rule "CLK width" (condition "A.hasNetclass('CLK')") (constraint track_width (min 0.20mm) (opt 0.25mm)))`.

- **Condition** uses A for an object and B for a second object in pair checks. Add `(layer outer)` inside the rule to narrow it to external copper.

![Match CLK · Min 0.20 mm · Last match first](./assets/controls.svg)

- **min** and **max** bound allowed dimensions. **opt** guides routing. Matching constraints are evaluated from bottom to top, so put specific exceptions after general rules.

- **Check rule syntax** catches malformed expressions that prevent DRC. Select a track and use **Inspect → Constraints Resolution** to confirm the effective width.
