---
name: fusion-linked-components
title: "External components, Derive and Break Link"
description: "Reference a whole design or selected design objects and control where updates stop."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["External Component", "Derive", "Break Link"]
sources:
  - title: "Autodesk Fusion · Copy and reuse components"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/GUID-9EDE876B-6A97-47E9-AB87-F27ADFFDCEE9.htm"
  - title: "Autodesk Fusion · Derive design features from one design into another"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-DERIVE.htm"
  - title: "Autodesk Fusion · Break the link between an external component and the assembly"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-BREAK-LINK.htm"
  - title: "Autodesk Fusion · Update components in an assembly"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-UPDATE-ASSEMBLY.htm"
---

# External components, Derive and Break Link

An inserted external component keeps its source document. A derived feature carries selected objects into a different design.

- In the **Data Panel**, right-click a saved design → **Insert into Current Design**. Position the occurrence. Use **Edit In Place** for source edits in assembly context.

- From the source use **Solid → Create → Derive** for a new or existing destination. From the receiving design use **Insert → Insert Derive** to choose a source.

![Links between documents](./assets/controls.svg)

- Include only needed bodies, sketches, construction geometry or parameters. Right-click the timeline entry → **Edit Derive Feature** to change this selection.

- In a hybrid design right-click an external component → **Break Link**. **Component only** keeps child links. **Include subcomponents** severs those too. Localized copies stop receiving source updates.
