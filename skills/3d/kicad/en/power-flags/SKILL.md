---
name: kicad-power-flags
title: "Power net names and PWR_FLAG drivers"
description: "Separate the global rail name from ERC’s requirement for a power output."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Schematic Editor", "Power Symbols", "PWR_FLAG", "Power Input", "ERC"]
sources:
  - title: "KiCad 9.0 · Schematic Editor · Power Symbols"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#power-symbols"
  - title: "KiCad 9.0 · Schematic Editor · PWR_FLAG"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#pwr-flag"
  - title: "KiCad 9.0 · Schematic Editor · Power pins and power flags"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#power-pins-and-power-flags"
---

# Power net names and PWR_FLAG drivers

Press **P** in the Schematic Editor for **Place → Place Power Symbols**. Select the rail and snap its pin to a wire or pin endpoint.

- **Value** defines the global net name in KiCad 8 and 9. Editing the value of a placed power symbol changes which rail it joins.

- **Power input** pins need a driver. A passive connector supplying a rail does not declare a power output, even if the rail has a name.

![Named rail · Power output · Shared node](./assets/controls.svg)

- **PWR_FLAG** in the `power` library contributes one power output pin. Place it on an externally driven net that lacks such a pin, including the return if needed.

- **Inspect → Electrical Rules Checker** distinguishes missing drivers from output conflicts. A regulator output already typed as power output normally needs no flag.
