---
name: cinema-4d-simulation-connectors
title: "Rigid connectors, springs and point attachments"
description: "Constrain rigid motion at a joint, restore a rest length or join simulated points."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Hinge", "Spring", "Connector tag"]
sources:
  - title: "Cinema 4D 2026 · Connector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DYNCONSTRAINTOBJECT.html"
  - title: "Cinema 4D 2026 · Connector · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DYNCONSTRAINTOBJECT-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Spring · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DYNSPRINGOBJECT-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Connector Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TPBDCONSTRAINT-ID_TAGPROPERTIES.html"
---

# Rigid connectors, springs and point attachments

Constrain rigid motion at a joint, restore a rest length or join simulated points.

- In **Simulate → Connectors** choose a Connector and assign the two rigid bodies. Place its axis at the joint. Fixed removes relative motion, Hinge allows one rotation and Slider one translation.

- Set Hinge angular limits in the connector’s local frame. Use **Ignore Collisions** only for linked partners that should overlap. Enable breaking force or torque to release the joint under load.

![Hinge (Angular Limit) · Spring (Damping) · Connector tag (Search Radius)](./assets/controls.svg)

- For **Spring**, link Object A and B and choose attachment points. Click **Set Rest Length** in the neutral pose. Stiffness increases restoring force, Damping removes oscillation.

- The **Connector tag** creates point constraints for deformable simulations. Restrict target tags, set Search Radius just above the intended gap and press Create. Inspect connections before changing Target Length.
