---
name: sketch-overlay-options
title: "Overlay anchors, triggers and dismissal"
description: "Position overlays against a screen or trigger and control outside clicks and stacking."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Overlay", "Backdrop", "Origin", "Offset", "Trigger"]
sources:
  - title: "Using Overlays"
    url: "https://www.sketch.com/docs/prototyping/overlays/"
  - title: "Adding Links"
    url: "https://www.sketch.com/docs/prototyping/adding-links/"
---

# Overlay anchors, triggers and dismissal

Select the destination frame and enable **Inspector → Prototype → Set as overlay**. Click **Aligned to View** to open **Overlay Options**.

- Set **View** for screen-relative placement or **Layer** to follow the trigger. Pick one of nine **Origin** points and set horizontal and vertical **Offset**.

- Use **Backdrop → Color** for dimming or **Blur** for background softening. Outside **Interactions → None** ignores clicks, **Closes Overlay** dismisses, **Allow All** leaves uncovered links active.

![View alignment stays centered while Layer alignment follows the trigger](./assets/overlay-options.svg)

- Link a layer to this frame with **I**. On the trigger choose **Tap**, **Hover**, **Press** or **Toggle on Tap**. Press lasts while held, Toggle persists until tapped again.

- Under **Target Overlay**, override alignment for one link or Hotspot. Drag its translucent preview on the Canvas. Later default changes skip overridden settings.

- Enable **Close existing overlays** on the incoming interaction to replace open overlays. Leave it off to stack them.
