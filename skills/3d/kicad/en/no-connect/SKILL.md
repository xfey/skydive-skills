---
name: kicad-no-connect
title: "Intentional open pins and no-connect flags"
description: "Record an intentional open circuit at a specific pin and distinguish it from a forbidden connection."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "No Connect", "Unconnected Pin", "ERC", "Q"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · No-connection flag"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#no-connection-symbols"
  - title: "KiCad 9.0 · Schematic Editor · Pin Electrical Types"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#pin-electrical-types"
  - title: "KiCad 9.0 · Schematic Editor · Connections ERC checks"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#connections_erc_checks"
---

# Intentional open pins and no-connect flags

In the Schematic Editor hover over the exposed pin end and press **Q** for **Place → Place No Connect Flags**. The cross sits at the electrical endpoint.

- **An empty pin** may generate an ERC marker. The flag records the decision on this symbol instance without changing the library part.

- **A wired pin** with a flag can trigger a separate violation. Select and delete the cross before connecting the pin with **W**.

![Open end · Intentional open · Wired pin](./assets/controls.svg)

- **Stacked pins** at identical coordinates normally join. A no-connect flag prevents that automatic connection between stacked pins.

- **Unconnected** as a library pin electrical type applies to every instance. Use it for a terminal the device specification requires to remain open.
