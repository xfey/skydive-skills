---
name: sketch-progressive-blur
title: "Layer, background and progressive blur"
description: "Choose the blurred surface and shape the falloff with linear or radial stops."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Layer Blur", "Background Blur", "Progressive Blur", "Saturation"]
sources:
  - title: "Layer and Background Blur"
    url: "https://www.sketch.com/docs/components-and-styles/styling/effects/layer-and-background/"
  - title: "Effects"
    url: "https://www.sketch.com/docs/components-and-styles/styling/effects/"
---

# Layer, background and progressive blur

Use **Inspector → Effects → + → Layer Blur** for the selected content or **Background Blur** for layers behind it. Click the icon beside the effect to open its controls.

- For Background Blur lower the fill opacity so the backdrop shows through. A translucent colored fill also tints the result.

- **Uniform Blur** applies one intensity across the entire area. Set **Blur** with the slider or enter a value.

![Constant, left-to-right and center-out blur intensity profiles](./assets/progressive-blur.svg)

- For **Linear Progressive Blur**, click the effect name and drag the canvas stops to set the direction and extent. Click the line for another stop.

- For **Radial Progressive Blur**, reposition the center and drag the outer stop to size the transition. Invert to swap sharp and soft regions.

- Background **Saturation** changes color intensity independently of blur. Double-click that slider to restore its default.
