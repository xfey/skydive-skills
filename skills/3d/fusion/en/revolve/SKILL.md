---
name: fusion-revolve
title: "Revolve axis projection and angular extents"
description: "Control radial dimensions, axis location and the start and stop faces of a revolve."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Revolve", "Project Axis", "Extent Type"]
sources:
  - title: "Autodesk Fusion · Revolve a solid body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-REVOLVE-SOLID.htm"
  - title: "Autodesk Fusion · Revolve reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-D74BB28A-9570-43AD-97A4-E094021C036B.htm"
---

# Revolve axis projection and angular extents

Use **Design → Solid → Create → Revolve** with a closed profile or planar face and a linear **Axis**.

- Sketch the radial section on one side of a centerline. Touching the axis fills the center. Leaving a gap of r creates an inner diameter of 2r for a full turn.

- **Project Axis** projects an out-of-plane reference into the profile plane. Clear it to rotate around the original spatial line. This changes the swept radius.

![Profile distance from the axis](./assets/controls.svg)

- **Full** turns 360°. **Partial** accepts an angle. Use **One Side**, **Two Sides** or **Symmetric** to distribute the sweep around the sketch plane.

- **To Object** stops at a selected face, body or plane. Use **Cut** for a revolved recess or **New Body** to keep the swept volume separate.
