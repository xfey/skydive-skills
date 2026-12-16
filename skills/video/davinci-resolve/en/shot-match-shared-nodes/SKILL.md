---
name: davinci-resolve-shot-match-shared-nodes
title: "RGB Parade matching, Gallery wipes and Shared Nodes"
description: "Match local corrections against a still and control which contrast adjustments stay linked across clips."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [shot matching, Parade, stills, Shared Nodes]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · Using Shared Nodes · pp. 3297–3299"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Cullen Kelly · Shot balance"
    url: "https://www.youtube.com/watch?v=zudyhWzuwVE"
---

# RGB Parade matching, Gallery wipes and Shared Nodes

Compare the same neutral range in both images. A gallery still freezes a reference. A **Shared Node** propagates edits to every linked instance.

1. On `Color` (**Shift+6**), right-click the viewer on a balanced shot → `Grab Still`. Select the target clip and double-click the still in `Gallery`. Drag the wipe over the reference area. **Option+W** (Windows **Alt+W**) swaps sides.
2. Choose `Scopes > Parade` and RGB. In `Primaries > Color Bars`, match dark detail with `Lift`, bright neutrals with `Gain`, then midtones with `Gamma`. Compare channel spacing within each patch.

![Blue is elevated in the target highlights](./assets/parade.svg)

3. Disable `Image Wipe`. On the reference shot add a serial node with **Option+S** (Windows **Alt+S**), label it **Scene**, set the desired contrast and right-click → `Save as Shared Node`.
4. On the target clip right-click empty node space → `Add Node > Scene`. Insert it in the green connection after balance. Toggle `Lock Node` off to adjust both shots, then lock again.
5. Keep shot-specific trims upstream of Scene. `Convert to Corrector` breaks the link for just that instance.

![Two independent balances feed instances of the same look](./assets/link.svg)
