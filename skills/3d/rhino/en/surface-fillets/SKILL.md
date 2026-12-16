---
name: rhino-surface-fillets
title: "Surface fillets, edge handles and rail types"
description: "Choose a fillet input and specify whether radius or rail spacing governs the blend."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["FilletSrf", "VariableFilletSrf", "FilletEdge", "RollingBall", "DistBetweenRails", "AddHandle"]
sources:
  - title: "McNeel · Rhino 8 · ChamferSrf"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/chamfersrf.htm"
  - title: "McNeel · Rhino 8 · VariableFilletSrf"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/variablefilletsrf.htm"
  - title: "McNeel · Rhino 8 · FilletEdge"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/filletedge.htm"
---

# Surface fillets, edge handles and rail types

Two independent faces and an existing joined edge use different selection sequences.

- In **Surface → Fillet Surfaces** (`_FilletSrf`), set **Radius** and pick near the sides to keep. **Extend** lets the result continue to the face limits. Use **Trim** to cut back the inputs.

- For a varying size between faces use **Variable Fillet Surfaces** (`_VariableFilletSrf`). For an existing polysurface edge use **Solid → Fillet Edge → Fillet Edge** (`_FilletEdge`) and optionally **ChainEdges**.

![Surface fillets, edge handles and rail types · RollingBall / DistBetweenRails / AddHandle](./assets/controls.svg)

- **AddHandle** sets local values along the edge. Only added handles can be removed. **LinkHandles** updates the others when one changes. Preview tight corners before **TrimAndJoin**.

- **RollingBall** fixes the generating radius. **DistBetweenRails** controls the separation between contact rails. **DistFromEdge** measures from the original edge, so a changing face angle changes the result.
