---
name: logic-pro-automation-lanes
title: "Track and region automation editing"
description: "Choose where automation is stored, isolate a level change with boundary points and convert between scopes."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Track Automation", "Region Automation", "Marquee"]
sources:
  - title: "Apple · Logic Pro · Track automation vs. region automation"
    url: "https://support.apple.com/guide/logicpro/track-automation-vs-region-automation-lgcp967649d0/mac"
  - title: "Apple · Logic Pro · Add automation points"
    url: "https://support.apple.com/guide/logicpro/add-automation-points-lgcpb1a3327b/mac"
  - title: "Apple · Logic Pro · Adjust a range of automation points"
    url: "https://support.apple.com/guide/logicpro/adjust-a-range-of-automation-points-lgcpb1a31d82/mac"
---

# Track and region automation editing

Track automation belongs to the timeline. Region automation belongs to a region and travels with its copies and loops.

1. Press **A** (`Mix > Show Automation`). In the track header switch `Track` or `Region`, then choose a parameter such as Volume from the automation parameter menu.

2. Click the curve to add points. Drag up or down for values and sideways for time. With Region selected, draw inside the target region’s bounds.

3. For a local offset, select the region and choose `Mix > Create Track Automation > Create 2 Automation Points at Region Borders`. Move the inner segment vertically.

![A bounded level change](./assets/diagram.svg)

4. For a smaller interval drag the Marquee tool across the curve and click the selection to add boundary points. Drag the enclosed portion for the adjustment.

5. Open `Mix > Convert Automation`. Choose a visible-parameter conversion to transfer one curve or the All variant to transfer every parameter between Track and Region.
