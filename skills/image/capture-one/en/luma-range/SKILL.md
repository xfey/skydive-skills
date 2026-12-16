---
name: capture-one-luma-range
title: "Luma Range handles, falloff and edge sensitivity"
description: "Intersect a spatial mask with a brightness interval to limit a local adjustment to selected tones."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Luma Range", "Display Mask", "Falloff", "Radius", "Sensitivity"]
sources:
  - title: "Creating a Luma Range Mask"
    url: "https://support.captureone.com/hc/en-us/articles/360002622857-Creating-a-Luma-Range-Mask"
  - title: "Editing the Luma Range Mask"
    url: "https://support.captureone.com/hc/en-us/articles/360002622897-Editing-the-Luma-Range-Mask"
  - title: "Combine Masks"
    url: "https://support.captureone.com/hc/en-us/articles/31021514753053-Combine-Masks"
---

# Luma Range handles, falloff and edge sensitivity

Intersect a spatial mask with a brightness interval to limit a local adjustment to selected tones.

1. Create a Subject mask. In 16.7+ right-click the layer and choose **Intersect Mask With > Luma Range**. Earlier builds use the **Luma Range** button on the selected layer.

2. Enable **Display Mask**. Move the upper **Range** handles to bracket tones at full strength, for example 80–180 on the 0–255 scale. Dark values lie on the left.

![Subject (Spatial selection) · Range · 80–180 (Falloff · 60–200) · Intersection (Subject midtones)](./assets/controls.svg)

3. Move the lower **Falloff** handles to 60 and 200 for two 20-level fades. Align each with its upper handle for an abrupt cutoff. **Invert Range** selects the opposite tones.

4. **Radius** sets edge width in pixels. At **Sensitivity 0** the edge simply blurs. Start near **50** to protect strong boundaries. Click **Apply** and reopen the component to retune it.
