---
name: sketch-scroll-areas
title: "Scroll areas and fixed elements"
description: "Define viewport overflow, nest independent scroll directions and pin layers or Hotspots."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Scroll Area", "viewport", "Fix position when scrolling", "pins"]
sources:
  - title: "Creating scrolling effects"
    url: "https://www.sketch.com/docs/prototyping/creating-scrolling-effects/"
  - title: "Creating fixed elements"
    url: "https://www.sketch.com/docs/prototyping/creating-fixed-elements/"
  - title: "Adding Links"
    url: "https://www.sketch.com/docs/prototyping/adding-links/"
---

# Scroll areas and fixed elements

Draw a frame with **F**. In **Inspector → Prototype** choose its scroll direction. Content must exceed the viewport along that axis.

- On a top-level frame, **Frame** uses its bounds as the viewport. A 900-point content height inside 600 points gives 300 points of vertical travel.

- For **Custom** set explicit viewport dimensions or choose a template. An undefined custom viewport prevents scrolling in Mac, web and iOS previews.

![A fixed header and horizontal strip inside a vertically scrolling frame](./assets/scroll-areas.svg)

- For a nested scroll area, size a child frame to its visible bounds and choose its direction. Extend its children beyond those bounds, for example horizontally within a vertical page.

- Select a layer or Hotspot and enable **Fix position when scrolling** or use **Prototype → Fix Layer Position when Scrolling**. Explicit edge pins override automatic placement by proximity.

- On a link, **Maintain scroll position after click** carries the scroll offset to the next frame. This controls navigation separately from fixing a layer.
