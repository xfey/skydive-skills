---
name: bambu-studio-dovetail
title: "Dovetail groove and sliding clearance"
description: "Shape an interlocking cut and reserve enough material around the socket."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Cut", "Mode", "Dovetail", "Groove", "Width", "Depth"]
sources:
  - title: "Bambu Lab Wiki · Cut Tool"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/cut-tool"
  - title: "BambuStudio · GLGizmoAdvancedCut.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoAdvancedCut.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Dovetail groove and sliding clearance

**Prepare → Cut** (**C** on macOS, Windows and Linux) → **Mode → Dovetail**. Move and rotate the plane until the joint crosses solid material and the sliding direction is unobstructed.

- Under **Groove**, **Width** sets the joint base at the cutting plane. **Depth** sets penetration. Increase depth only while solid walls remain behind the socket.

- **Flap Angle** controls the outward flare of the tongue. **Groove Angle** changes the receiving profile. Compare the cross-section at both ends on a tapered body.

![Flared tongue / Matching groove](./assets/controls.svg)

- Use the width **Tolerance** for sliding clearance and depth tolerance to prevent bottoming out. Too much side clearance allows lateral play even when fully seated.

- Keep both sides and choose **Perform cut**. If a non-manifold warning appears, repair the affected half and inspect the narrowest throat in **Preview**.
