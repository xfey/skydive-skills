---
name: davinci-resolve-magic-mask-title
title: "Place a title behind a moving subject with Magic Mask 2"
description: "Stack a masked duplicate over Text+ and route its blue key to Alpha Output in Resolve Studio 20."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Magic Mask 2, Alpha Output, Text+, occlusion, Studio]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 139 · Magic Mask"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Darren Mostyn · AI Magic Mask in Resolve 20"
    url: "https://www.youtube.com/watch?v=DmQKedj3r2E"
---

# Place a title behind a moving subject with Magic Mask 2

For a walk-through title, V1 supplies the entire picture and V3 restores only the person in front of the letters.

1. On `Edit` (**Shift+4**), hold **Option** (Windows **Alt**) and drag the V1 video straight up to V3. Snap both ends to V1. Place `Effects > Titles > Text+` on V2 and size the title across the subject.

![Aligned picture, title and masked foreground tracks](./assets/stack.svg)

2. On `Color` (**Shift+6**) select the **V3** clip. Open `AI Magic Mask 2`. On a clear frame click the torso with +. Use − inside any background picked up between the arms. Click `Toggle Mask Overlay`.
3. Click `Track Forward and Reverse`. On a missed frame use the + or − paint brush for a one-frame repair. For a longer error refine the clicks and track the affected range again.
4. Right-click empty node space → `Add Alpha Output`. Connect the mask node’s blue square to the blue output on the right. Keep the green RGB path intact. Turn off the overlay.

![Green image and blue key follow separate paths out of V3](./assets/alpha.svg)

5. If the title vanishes everywhere, disable V1 and V2 briefly. V3 should show the isolated subject. A full picture means the key is missing or solid white.
