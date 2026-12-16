---
name: capture-one-moire-grain
title: "Local Moiré correction and Film Grain size"
description: "Moiré correction suppresses false patterns. Film Grain introduces controlled random texture independently of the original sensor noise."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Moiré", "Pattern", "Film Grain", "Granularity"]
sources:
  - title: "Reducing Moiré"
    url: "https://support.captureone.com/hc/en-us/articles/360002615798-Reducing-Moir%C3%A9"
  - title: "The Film Grain tool overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002616398-The-Film-Grain-tool-overview"
  - title: "Overview of Layers and Masks"
    url: "https://support.captureone.com/hc/en-us/articles/360002601658-Overview-of-Layers-and-Masks"
---

# Local Moiré correction and Film Grain size

Moiré correction suppresses false patterns. Film Grain introduces controlled random texture independently of the original sensor noise.

1. At 100% locate repeated rainbow bands in fine lines. Create an adjustment layer in **Layers & Masks** and paint the affected area with **B**.

2. In **Moiré**, increase **Amount** in small steps and adjust **Pattern** for the width of the interference. Reduce both if genuine narrow stripes start to disappear.

![Moiré (Repeating interference) · Fine Grain (Fixed size) · Granularity (Coarser grain)](./assets/controls.svg)

3. For overall texture select the base image, then choose **Film Grain > Type**. Use **Impact** for grain contrast and **Granularity** for size.

4. **Fine Grain** locks Granularity. Choose another type for adjustable grain size. With a scaled export, use Recipe Proofing at 100% to judge the final texture.
