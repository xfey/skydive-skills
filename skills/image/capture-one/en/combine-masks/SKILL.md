---
name: capture-one-combine-masks
title: "Add, subtract and intersect editable masks"
description: "In 16.7+, multiple mask components can share one layer, one set of adjustments and one opacity control."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Combine Masks", "Add", "Subtract", "Intersect"]
sources:
  - title: "Combine Masks"
    url: "https://support.captureone.com/hc/en-us/articles/31021514753053-Combine-Masks"
  - title: "Creating a Luma Range Mask"
    url: "https://support.captureone.com/hc/en-us/articles/360002622857-Creating-a-Luma-Range-Mask"
  - title: "AI Masking"
    url: "https://support.captureone.com/hc/en-us/articles/14055231933853-AI-Masking"
---

# Add, subtract and intersect editable masks

In 16.7+, multiple mask components can share one layer, one set of adjustments and one opacity control.

1. Select the existing layer in **Layers & Masks**, click **Combine Mask** and choose the operation before drawing or generating the next mask.

2. **Add** includes either area. Use a brush to bring missing parts back into a Subject selection without flattening the AI component.

![Add (A ∪ B) · Subtract (A − B) · Intersect (A ∩ B)](./assets/controls.svg)

3. **Subtract** removes the overlap from the current mask. Subtract People from a linear gradient to keep the gradient off people. Reversing the order changes the result.

4. **Intersect** keeps only shared coverage. Intersect Subject with a radial gradient, expand the group and move the gradient independently. Luma Range and gradient controls remain editable.
