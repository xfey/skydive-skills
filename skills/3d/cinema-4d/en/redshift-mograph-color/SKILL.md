---
name: cinema-4d-redshift-mograph-color
title: "MoGraph color through Redshift User Data"
description: "Feed each clone’s color into one shared Standard Material using its MoGraph attribute."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["RSMGColor", "Redshift", "Fields Color", "Color User Data", "Standard Material"]
sources:
  - title: "Redshift · Cinema 4D MoGraph"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Cinema+4D+MoGraph.html"
  - title: "Redshift · Color User Data"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Color+User+Data.html"
  - title: "Redshift · Color Correct"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Color+Correct.html"
  - title: "Redshift · Standard Material"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Standard_Material.html"
---

# MoGraph color through Redshift User Data

Feed each clone’s color into one shared Standard Material using its MoGraph attribute.

- On a Cloner add a Plain Effector. In **Parameter → Color Mode** choose Fields Color and add a Linear Field with a Gradient in Color Remap. Apply one Redshift material to the Cloner.

- Open **Node Editor** with **⇧⌥F2** (Windows **Shift+Alt+F2**). Press **C** there and add **Color User Data**. In Attribute Name presets choose **MoGraph → Color (RSMGColor)**.

![Fields Color (Cloner) → Color User Data (RSMGColor) → Standard Material (Base Color)](./assets/controls.svg)

- Wire Out Color to **Standard Material → Base Color**. Insert Color Correct between them for saturation control. A conspicuous Default color identifies missing attributes in Render View.

- Use **Scalar User Data → RSMGWeight** for a single weight driving roughness through a Ramp. Object display color uses a different attribute and can remain constant across all clones.
