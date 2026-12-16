---
name: unity-rendering-layers
title: "URP Rendering Layers and custom shadow masks"
description: "Route lights and decals independently of camera visibility and separate lighting from shadow casting."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Rendering Layers", "Light Layers", "Custom Shadow Layers"]
sources:
  - title: "Unity 6 · Enable Rendering Layers for Lights in URP"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/features/rendering-layers-lights.html"
  - title: "Unity 6 · Enable Rendering Layers for Decals in URP"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/features/rendering-layers-decals.html"
---

# URP Rendering Layers and custom shadow masks

**URP Asset → Lighting → ⋮ → Advanced Properties**

Route lights and decals independently of camera visibility and separate lighting from shadow casting.

- Enable **Use Rendering Layers**. Look for Rendering Layers in Unity 6 when following older Light Layers workflows.

- Name bits under **Edit → Project Settings → Tags and Layers → Rendering Layers**. Preserve the regular GameObject Layer for camera and physics filtering.

- Set **Mesh Renderer → Additional Settings → Rendering Layer Mask** on the receiver. A renderer can belong to multiple rendering layers.

![Light 0011 · Renderer 0110 · Shared 0010 · lit](./assets/controls.svg)

- On the Light expose advanced properties and edit **Rendering → Rendering Layers**. One common enabled bit allows that realtime light to affect the renderer.

- Enable **Custom Shadow Layers** on the light to choose casters independently. A caster can block the light while receiving none of its direct illumination.

- For decals enable rendering layers on the **Decal** Renderer Feature and intersect the projector mask with receiver masks separately.
