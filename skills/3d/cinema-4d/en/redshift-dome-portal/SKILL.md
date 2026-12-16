---
name: cinema-4d-redshift-dome-portal
title: "Dome HDRI orientation and Portal Light direction"
description: "Place environment highlights by rotation and sample an exterior environment through a defined opening."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Redshift", "Dome Light", "Heading", "Portal Light"]
sources:
  - title: "Redshift · C4D Dome Light"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/C4D_Dome+Light.html"
  - title: "Redshift · C4D Portal Light"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/C4D_Portal+Light.html"
  - title: "Redshift · Color Management - OCIO ACES"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Color+Management+-+OCIO+ACES.html"
---

# Dome HDRI orientation and Portal Light direction

Place environment highlights by rotation and sample an exterior environment through a defined opening.

- Create **⇧C → Dome Light**. Load an equirectangular HDR or EXR into **Texture**. Match the image’s linear color space. Tint Color multiplies the texture, so use white for neutral output.

- Rotate Heading to move bright directions and reflected features together. Exposure −1 EV halves illumination. Disable Background to remove the visible dome while retaining its lighting.

![Dome Light (HDRI) · Heading (Rotate environment) · Portal Light (+Z inward)](./assets/controls.svg)

- For an environment-lit opening use **Portal Light**. Fit Size X and Y to the opening and point local **+Z** toward the interior. Use Custom Environment to supply a specific environment material.

- Portal Tint Color multiplies the incoming light. **Portal Transparency** changes the portal’s visible appearance to camera, reflection and refraction rays. Check these separately in Render View.
