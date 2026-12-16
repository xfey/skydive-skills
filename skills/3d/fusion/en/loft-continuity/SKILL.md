---
name: fusion-loft-continuity
title: "Loft section order, rails and end continuity"
description: "Connect ordered sections using boundary rails or a centerline and choose G0, G1 or G2 end behavior."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Loft", "Rail", "Centerline", "Continuity"]
sources:
  - title: "Autodesk Fusion · Loft a solid body"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-LOFT-SOLID.htm"
  - title: "Autodesk Fusion · Loft reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-EC6CECCD-55C1-4B08-95E4-5B1EEDE78D07.htm"
  - title: "Autodesk Fusion · Loft reference (Surface)"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-REF-LOFT-DLG.htm"
---

# Loft section order, rails and end continuity

Choose **Design → Solid → Create → Loft**. Select at least two sections in travel order. Use **Reorder** if the preview doubles back.

- Compare corresponding points around closed sections. Align their connections before adding guides so that the loft does not twist between profiles.

- **Rail** controls a boundary between sections. Each rail must intersect every section and reach the first and last. Use tangent-continuous chains for multi-segment rails.

![Continuity at a shared boundary](./assets/controls.svg)

- **Centerline** uses one path to orient intermediate sections like a sweep. It can pass inside the profiles without touching their edges.

- **Free** leaves the end direction unconstrained, allowing a G0 corner. **Direction** sets an angle from a sketch plane. At a body edge or face use **Tangent** for G1 or **Smooth** for G2.
