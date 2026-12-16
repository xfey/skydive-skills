---
name: photoshop-spot-varnish-channel
title: "Spot channels, ink coverage and preview solidity"
description: "Build a separate printing plate and distinguish channel values from the Solidity preview setting."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [spot channel, varnish, separations, prepress]
sources:
  - title: "Work with spot color channels in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/color-effects-techniques/work-with-spot-color-channels.html"
  - title: "Embed color profiles in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/color-profiles/embed-color-profiles.html"
---

# Spot channels, ink coverage and preview solidity

Each spot channel represents a separate ink or varnish plate over the process image. Use the exact ink name supplied by the printer.

1. To derive coverage from an existing layer, **Cmd-click** (Windows **Ctrl-click**) the layer or mask thumbnail to load its opacity as a selection.
2. Open `Window > Channels`. Choose **New Spot Channel** from the panel menu. Enter the agreed name, for example `Varnish`, and choose a contrasting preview color.
3. Deselect with **Cmd+D** (Windows **Ctrl+D**) and view the channel alone. **Black** prints full ink, **white** prints none. Gray specifies a tint. Paint in this channel to change actual coverage.

![Varnish plate · Process artwork, Spot alone, Registration overlay](./assets/diagram.svg)

4. Double-click the thumbnail. **Solidity 0–100%** simulates ink opacity in the composite preview. Use a low value for transparent varnish and a high value for opaque ink. Plate values stay fixed.
5. Save as PSD or TIFF with **Spot Colors** enabled. Reopen the copy in **Channels** to see the separate named plate.

![Spot channel values · Black, White, Solidity](./assets/settings.svg)
