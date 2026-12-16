---
name: kicad-gerber-plot
title: "Gerber layer plots, X2 attributes and job files"
description: "Generate registered copper, mask, legend and profile artwork for fabrication."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Gerber X2", "Plot", ".gbrjob", "Fabrication Outputs"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Fabrication outputs and plotting"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#fabrication_outputs_and_plotting"
  - title: "KiCad 9.0 · PCB Editor · Plotting options"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#plotting_options"
  - title: "KiCad 9.0 · PCB Editor · Gerber options"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#gerber_options"
---

# Gerber layer plots, X2 attributes and job files

In the PCB Editor refill with **B**, then open **File → Plot** and choose **Gerber**. Set a dedicated output directory for this board revision.

- **Layers** include used copper layers, required mask and silk sides and `Edge.Cuts`. Select paste layers for stencil artwork. Leave drawing frames out of manufacturing plots.

- **Plot origin** must match drilling. Use the same absolute or drill/place datum for both. Subtracting solder mask from silk clips markings at openings.

![Layer selection · Shared datum · Gerber files](./assets/controls.svg)

- **X2** carries attributes for compatible CAM tools. Choose standard `.gbr` or Protel-style extensions to match the receiving workflow.

- **Plot** writes layer files. The optional `.gbrjob` describes the set and stackup. Generate drills separately. Via tenting moved from plot settings in 8.0 to Board Setup in 9.0.
