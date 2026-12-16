---
name: unreal-engine-umg-anchors
title: "Canvas anchors, alignment and Z order"
description: "Position widgets relative to their parent and control how slots stretch."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Widget Blueprint", "Canvas Panel", "Anchors", "Alignment"]
sources:
  - title: "Epic Games · UMG Anchors in Unreal Engine UI"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/umg-anchors-in-unreal-engine-ui?application_version=5.6"
  - title: "Epic Games · UMG UI Designer Quick Start Guide in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/umg-ui-designer-quick-start-guide-in-unreal-engine?application_version=5.5"
---

# Canvas anchors, alignment and Z order

**Widget Blueprint → Designer → Hierarchy → Canvas Panel child → Details → Slot**

Position widgets relative to their parent and control how slots stretch.

- Open **Anchors** presets. Min and Max are fractions of the parent. (0,0) is top left and (1,1) bottom right.

- On an axis with coincident anchors, offsets define position and size. **Alignment** chooses the fraction of widget size subtracted from the position.

- For centering set both anchors and alignment to (0.5,0.5) and position to zero. Changing the render transform pivot alone only changes the transform centre.

![Anchor / Reference · Stretch / Margins · Z order / Overlap](./assets/controls.svg)

- Separate anchors on one axis to stretch. Offsets on that axis become opposing margins. Use full stretch and zero margins to fill the parent.

- Higher **ZOrder** draws above lower values in the same Canvas. Preview with **Screen Size** at different aspect ratios and inspect edge distances.
