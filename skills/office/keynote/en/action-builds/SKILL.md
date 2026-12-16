---
name: keynote-action-builds
title: "Build In, Action and Build Out on one object"
description: "Combine an entrance, simultaneous transformations and an exit without duplicating the slide."
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["Build In", "Action", "Build Out", "Add Action"]
sources:
  - title: "Animate objects onto and off a slide in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/animate-objects-onto-and-off-a-slide-tan72234bb6/mac"
  - title: "Animate objects on a slide in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/animate-objects-on-a-slide-tanf96d92cb6/16.0/mac/1.0"
  - title: "Change the order and timing of builds in Keynote on Mac · Apple Support"
    url: "https://support.apple.com/guide/keynote/change-build-order-and-timing-tan3ad5f8d82/mac"
---

# Build In, Action and Build Out on one object

Combine an entrance, simultaneous transformations and an exit without duplicating the slide.

1. Select an object and choose `Animate > Build In > Add an Effect` for the entrance. Use **Build Out** to define its exit independently.

2. Under `Action > Add an Effect` select **Rotate** and set direction, **Angle** and **Rotations**. An action changes an object already on the slide.

3. Click **Add Action** or the red diamond below the object. Add **Scale** to set final size or **Opacity** to set final visibility.

![Build In — Appear · Action — Rotate + scale · Build Out — Disappear](./assets/diagram.svg)

4. In **Build Order**, put two Basic actions next to each other and set the second to **With Build** for a simultaneous transform. Emphasis effects such as Bounce must run separately.

5. Select a row and press Delete to remove one effect. `Change > None` clears the effects in the active animation tab.
