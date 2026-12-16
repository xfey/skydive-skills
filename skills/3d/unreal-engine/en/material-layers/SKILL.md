---
name: unreal-engine-material-layers
title: "Layer stacks, blend assets and Substrate slabs"
description: "Distinguish editable instance stacks from Substrate scattering operators."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Material Layers", "Material Attributes", "Substrate"]
sources:
  - title: "Epic Games · Using Material Layers in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/using-material-layers-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Overview of Substrate Materials in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/overview-of-substrate-materials-in-unreal-engine?application_version=5.5"
---

# Layer stacks, blend assets and Substrate slabs

**Material Editor → select main node → Details → Use Material Attributes**

Distinguish editable instance stacks from Substrate scattering operators.

- Connect **Material Attribute Layers** to Material Attributes. Set the default background layer on the node.

- Create a **Material Layer** asset with Set Material Attributes. Expose parameters inside it to reuse the surface in multiple stacks.

- A **Material Layer Blend** receives Bottom and Top attributes. Drive BlendMaterialAttributes Alpha with a mask, 0 for bottom and 1 for top.

![Layer / Attributes · Blend / Mask 0–1 · Slab / Scattering](./assets/controls.svg)

- In a Material Instance open **Layer Parameters**. Add layers, assign blends, reorder and expand each layer's overrides. Changing the stack can compile shaders.

- With **Project Settings → Rendering → Substrate** enabled, Slab BSDF nodes feed Front Material. Horizontal Blend mixes coverage and Vertical Layer stacks scattering. Enabling it requires a restart and shader compilation.

- Before saving a converted graph, retain the original material asset. Converting legacy inputs to Substrate nodes can make the saved graph unusable with Substrate disabled.
