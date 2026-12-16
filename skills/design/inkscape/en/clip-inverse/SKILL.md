---
name: inkscape-clip-inverse
title: "Clipping and inverse clipping"
description: "Hide geometry inside or outside an editable vector boundary."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Set Clip", "Set Inverse Clip", "Power clip", "Release Clip"]
sources:
  - title: "Inkscape · Guide · Clipping and Masking"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/clipping-and-masking.html"
  - title: "Inkscape · 1.4.2 source · lpe-powerclip.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-powerclip.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Clipping and inverse clipping

Hide geometry inside or outside an editable vector boundary.

1. Place a closed shape above the artwork. Group multiple boundary shapes first. Select the boundary and artwork together.

2. Use **Object → Clip → Set Clip** (**⌘M**, **Ctrl+M**). The upper silhouette retains the interior. Paint color and stroke thickness do not define the boundary.

![Clipping and inverse clipping · Top boundary · Keep inside · Keep outside](./assets/controls.svg)

3. For a hole choose **Set Inverse Clip (LPE)** from the same submenu. Adjust the **Power clip** effect in **Path → Path Effects**.

4. Enable clip editing in the **Node Tool (N)** to move boundary nodes. **Object → Clip → Release Clip** (**⌥M**, **Alt+M**) restores the clip geometry.
