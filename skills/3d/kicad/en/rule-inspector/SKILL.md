---
name: kicad-rule-inspector
title: "Clearance and constraint resolution reports"
description: "Trace an effective clearance or width back to its design rule."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Clearance Resolution", "Constraints Resolution", "DRC", "Hole Clearance"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Clearance and constraint resolution"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#clearance-and-constraint-resolution"
  - title: "KiCad 9.0 · PCB Editor · Constraint Clauses"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#constraint_clauses"
---

# Clearance and constraint resolution reports

In the PCB Editor select two copper objects and choose **Inspect → Clearance Resolution**. For a single object use **Inspect → Constraints Resolution**.

- **Clearance** is evaluated per applicable layer. Read the required gap and the rule sources. Objects on disjoint copper layers may have no ordinary copper spacing requirement.

- **Hole clearance** measures from the drilled edge. Copper clearance measures from the land. Selecting a via can therefore reveal several limits.

![Hole and ring · Copper gap · Winning rule](./assets/controls.svg)

- **Constraints** lists applicable values such as minimum, optimum and maximum track width. Compare these with the width entered under **E**.

- **DRC results** offer the same reports from relevant context menus. Recheck after changing net class priorities or custom rule order.
