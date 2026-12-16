---
name: cinema-4d-effector-stack
title: "Plain, Random and Delay in the effector list"
description: "Apply a controlled offset, scatter the result and smooth the combined motion."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["MoGraph", "Effector", "Plain", "Random", "Delay"]
sources:
  - title: "Cinema 4D 2026 · Cloner Object · Effectors"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_CLONER-ID_MG_MOTIONGENERATOR_GROUP_EFFECTORS.html"
  - title: "Cinema 4D 2026 · Plain · Parameter"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEPLAIN-ID_MG_BASEEFFECTOR_GROUPPARAMETER.html"
  - title: "Cinema 4D 2026 · Randomize · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OERANDOMIZE-ID_MG_BASEEFFECTOR_GROUPEFFECTOR.html"
  - title: "Cinema 4D 2026 · Delay · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEDELAY-MGDELAYEFFECTOR_GROUPEFFECTOR.html"
---

# Plain, Random and Delay in the effector list

Apply a controlled offset, scatter the result and smooth the combined motion.

- Select the Cloner before **MoGraph → Effector → Plain** to register it automatically. Otherwise drag it into **Cloner → Effectors**. Entries run from top to bottom.

- In **Plain → Parameter** enable Position and set Y to 100 cm. At full field value, 50% list strength × 60% effector strength gives 30 cm. **Cloner → Transform** sets the common base.

![Plain (P.Y +100 cm) → Random (Seed) → Delay (Spring)](./assets/controls.svg)

- Add **Random** with a fixed Seed for repeatable offsets. Use Noise with Animation Speed for evolving variation. Keep irrelevant scale or rotation channels disabled.

- Place **Delay** last to process both changes. **Even** blends uniformly, **Blend** approaches quickly then slows, **Spring** overshoots. Play from the beginning after changing order.
