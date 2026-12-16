---
name: rhino-grasshopper-geometry
title: "Grasshopper references, preview modes and Bake"
description: "Separate live Rhino inputs, computed viewport previews and baked document objects."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Grasshopper", "Reference", "Preview", "Bake"]
sources:
  - title: "McNeel · Rhino 8 · Grasshopper"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/grasshopper.htm"
---

# Grasshopper references, preview modes and Bake

Open **Tools → Grasshopper** (`_Grasshopper`). Canvas wires carry data from output sockets on the right to inputs on the left.

- Place **Params → Geometry → Curve**. Right-click it for **Set one Curve** or **Set Multiple Curves**, then select Rhino geometry. Editing a referenced curve in Rhino updates dependent components.

- Connect to a curve operation and adjust a **Number Slider**. Double-click a slider to edit its bounds and rounding. A **Panel** connected to an output displays its values.

![Grasshopper references, preview modes and Bake · Reference / Preview / Bake](./assets/controls.svg)

- The toolbar switches among no preview, wireframe and shaded preview. Right-click a component and toggle **Preview** to hide intermediate geometry. Disabling the solver instead pauses recomputation.

- Right-click a geometry output or component and choose **Bake**. Set its Rhino layer and confirm. Baked geometry persists independently. Repeating Bake adds another result, so hide the live preview when inspecting it.
