---
name: cinema-4d-joint-bind-weights
title: "Joint chains, Bind and normalized skin weights"
description: "Build a joint hierarchy, generate skinning weights and redistribute influence per point."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Weight Manager", "Joint Tool", "Bind", "Auto Normalize"]
sources:
  - title: "Cinema 4D 2026 · Joint · Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLCAJOINT-MDATA_MAINGROUP.html"
  - title: "Cinema 4D 2026 · Bind"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/45428.html"
  - title: "Cinema 4D 2026 · Weight Manager · Commands"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OWEIGHTMGR-ID_CA_WEIGHT_MGR_FUNCTION_GROUP.html"
  - title: "Cinema 4D 2026 · Weight Manager · Auto Weight"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OWEIGHTMGR-ID_CA_WEIGHT_MGR_AUTOWEIGHT_GROUP.html"
---

# Joint chains, Bind and normalized skin weights

Build a joint hierarchy, generate skinning weights and redistribute influence per point.

- Use **⇧C → Joint Tool**. With default modifiers **⌘+Click** (Windows **Ctrl+Click**) places each joint beneath the active one. Select an earlier joint to branch. Root Null adds a parent at the start.

- In the rest pose select the editable mesh and influencing joints. Use **Character → Bind**. The Weight tag stores point influences and the Skin child evaluates deformation.

![Joint Tool (⌘ · Ctrl) → Bind (Weight tag) → Auto Normalize (65% + 35% = 100%)](./assets/controls.svg)

- Open **Weight Manager → Auto Weight** to choose a solver and cap influences before calculating. Recalculating a full mesh can replace manual painting. Restrict edits to the intended points.

- Enable **Commands → Auto Normalize** while editing. If two joints share a point and one receives 65%, the other carries 35%. Lock completed influences before smoothing across the joint.
