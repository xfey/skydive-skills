---
name: unreal-engine-cine-camera
title: "Filmback, focal length and tracking focus"
description: "Match lens framing and focus distance while keeping sensor dimensions explicit."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Cine Camera Actor", "Filmback", "Tracking Focus"]
sources:
  - title: "Epic Games · Cinematic Cameras in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematic-cameras-in-unreal-engine?application_version=5.5"
---

# Filmback, focal length and tracking focus

**Cine Camera Actor → Details → Camera Component → Filmback**

Match lens framing and focus distance while keeping sensor dimensions explicit.

- Choose a preset or enter **Sensor Width / Height** in mm. Width divided by height gives the sensor aspect ratio.

- At fixed sensor width, increasing **Current Focal Length** narrows horizontal view. Horizontal FOV = 2 × atan(width ÷ (2 × focal length)).

- Lower **Current Aperture** f-stop for shallower depth of field. Lens Settings limit the available range. Physical exposure also responds to aperture changes.

![Sensor / Framing · Distance / Focus plane · f-stop / Depth](./assets/controls.svg)

- **Focus Settings → Manual** uses distance in cm or the eyedropper. **Tracking** follows Actor to Track with a Relative Offset.

- Enable **Draw Debug Focus Plane** to see the focus distance. Focus Offset shifts the plane. Smooth Focus Changes introduces lag controlled by Interp Speed.
