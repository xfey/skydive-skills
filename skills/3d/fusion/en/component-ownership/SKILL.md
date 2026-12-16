---
name: fusion-component-ownership
title: "Active components, bodies and independent copies"
description: "Control where sketches and bodies live and whether copied occurrences share edits."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Bodies", "Activate Component", "Paste New"]
sources:
  - title: "Autodesk Fusion · Bodies"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/GUID-C1AB4941-D7AD-4D27-A035-2FA9208635B6.htm"
  - title: "Autodesk Fusion · Create new components"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/GUID-5966BF6B-4135-49B3-B5BF-29A6577C9E72.htm"
  - title: "Autodesk Fusion · Activate a component in an assembly"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/GUID-C652E02F-0070-4DA0-A3E7-02BA9541D5A1.htm"
  - title: "Autodesk Fusion · Copy and reuse components"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/GUID-9EDE876B-6A97-47E9-AB87-F27ADFFDCEE9.htm"
  - title: "Autodesk Fusion · Enable modeling in an assembly"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-ENABLE-MODELING.htm"
---

# Active components, bodies and independent copies

A body is geometry inside a component. A component has a local origin and can participate in assembly relationships.

- In a hybrid design use **Assemble → New Component** and set the parent. For existing solids, right-click bodies → **Create Components from Bodies**. Earlier sketches remain with their original owner.

- Click the **Activate Component** dot in the Browser before sketching. The timeline filters to that component. Activate the root to see the full history.

![Definitions and occurrences](./assets/controls.svg)

- Copy an internal component and right-click the destination parent. **Paste** creates another occurrence sharing geometry. **Paste New** creates an independent definition for separate edits.

- In an assembly design, use **Edit In Place** for external components. **Utilities → Modeling Tools** exposes modeling tabs when internal modeling is needed.
