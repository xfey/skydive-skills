---
name: cinema-4d-xpresso-driver
title: "XPresso drivers and Range Mapper ports"
description: "Connect an exposed control to another parameter and convert its range in the XPresso Editor."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["XPresso", "Set Driver", "Range Mapper", "Set Driven"]
sources:
  - title: "Cinema 4D 2026 · Set Driven Keys"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5832.html"
  - title: "Cinema 4D 2026 · RangeMapper Operator · Parameters"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/GVRANGEMAPPER-ID_GVPORTS.html"
  - title: "Cinema 4D 2026 · RangeMapper Operator · Node Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/GVRANGEMAPPER-ID_GVPROPERTIES.html"
  - title: "Cinema 4D 2026 · User Data"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5826.html"
---

# XPresso drivers and Range Mapper ports

Connect an exposed control to another parameter and convert its range in the XPresso Editor.

- In **Attribute Manager → User Data → Add User Data** create a Real slider in ordinary units from 0 to 100. Right-click its name and choose **XPressions → Set Driver**.

- Right-click the destination parameter and choose **Set Driven (Absolute)** for a direct relationship. Use **Set Driven (Relative)** for relative mapping. Open the generated XPresso tag on the driven object.

![Set Driver (0 … 100) → Range Mapper (25 → 0.25) → Set Driven (0° … 90°)](./assets/controls.svg)

- Insert or edit **Range Mapper** between source output and destination input. Set Input Lower and Upper to 0 and 100. For a rotation choose a degree output range of 0° to 90°.

- With a straight Spline the normalized fraction is (x − min) ÷ (max − min). Input 25 produces 22.5°. Enable lower and upper clamps to prevent extrapolation beyond the endpoints.
