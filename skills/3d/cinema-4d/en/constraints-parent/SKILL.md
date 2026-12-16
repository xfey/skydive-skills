---
name: cinema-4d-constraints-parent
title: "Constraint channels and parent switching"
description: "Follow selected transform channels or hand control between targets without reparenting the object."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Constraint", "PSR", "Transform", "Aim", "Parent"]
sources:
  - title: "Cinema 4D 2026 · Constraint · Transform"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCACONSTRAINT-ID_CA_CONSTRAINT_TAG_PSR_GROUP.html"
  - title: "Cinema 4D 2026 · Constraint · Aim"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCACONSTRAINT-ID_CA_CONSTRAINT_TAG_AIM_GROUP.html"
  - title: "Cinema 4D 2026 · Constraint · Clamp"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCACONSTRAINT-ID_CA_CONSTRAINT_TAG_CLAMP_GROUP.html"
  - title: "Cinema 4D 2026 · Constraint · Parent"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCACONSTRAINT-ID_CA_CONSTRAINT_TAG_PARENT_GROUP.html"
---

# Constraint channels and parent switching

Follow selected transform channels or hand control between targets without reparenting the object.

- Add **Character Tags → Constraint** to the driven object. Enable **Transform** (PSR) and link a target. Disable S for independent scale or constrain individual axes.

- **Aim** rotates the selected axis toward a target. Add Up-Vector for roll control. **Clamp** limits location against a point, surface or other reference at a specified distance.

![Transform (P · S · R) · Aim (Axis + Up) · Parent (A 100% → B 100%)](./assets/controls.svg)

- Under **Parent → Targets** add A and B. Use Maintain Original to keep the starting offset. At the handoff frame use **Update Local Offsets** for the incoming target before transferring weight.

- Key A and B at 100% and 0%, then 0% and 100%. Adjacent keys give a switch. Separate them for a blend. Keep overall Strength at 100% for full control.
