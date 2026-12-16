---
name: fusion-contact-interference
title: "Contact sets, interference volume and section analysis"
description: "Limit motion at contact, detect solid overlap and inspect a temporary cutaway."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Contact Sets", "Interference", "Section Analysis"]
sources:
  - title: "Autodesk Fusion · Create contact sets"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-NEW-CONTACT-SET.htm"
  - title: "Autodesk Fusion · Detect interferences and coincident faces"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-INTERFERENCE.htm"
  - title: "Autodesk Fusion · Create a 3D section view"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-SECTION-ANALYSIS.htm"
---

# Contact sets, interference volume and section analysis

**Assemble** controls contact during motion. **Inspect** evaluates geometry at the current position.

- Use **Assemble → Enable Contact Sets**, then **Assemble → New Contact Set** to select interacting components. Suppress a set in the Browser to remove that interaction temporarily.

- **Enable All Contact** checks all components and can slow dragging. For joint-driven motion restrict contact to the pairs that can actually meet.

![Contact and overlap](./assets/controls.svg)

- **Inspect → Interference** accepts bodies or components. Click **Compute** and read **Volume**. **Include Coincident Faces** also reports touching faces with zero overlap volume. In parametric mode this tool only reports the interference.

- **Inspect → Section Analysis** takes a cut plane, distance and angle. **Flip** changes the visible side. Toggle the saved analysis in the Browser without splitting the solid.
