---
name: after-effects-roto-brush-foreground
title: "Roto Brush 3 segmentation, propagation and edge refinement"
description: "Set the base frame, correct propagation, reduce matte chatter and freeze the segmentation."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: [Roto Brush 3, Refine Edge, rotoscoping, Reduce Chatter, Freeze]
sources:
  - title: "Roto Brush and Refine Matte in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/roto-brush-and-refine-matte/roto-brush/roto-brush-refine-matte.html"
---

# Roto Brush 3 segmentation, propagation and edge refinement

Roto Brush propagates a foreground selection from a base frame across a span. Refine Edge estimates partial opacity along soft boundaries.

1. Match composition and footage frame rates and select **Full** resolution. Double-click the footage to open the **Layer** panel. Choose a base frame with a clear, representative outline.

2. Press **Option+W** (Windows **Alt+W**) for **Roto Brush Tool**. Paint green strokes inside foreground areas. Set **Version 3.0** in **Effect Controls > Roto Brush & Refine Edge**. **Option-drag** (Windows **Alt-drag**) to subtract background with red strokes.

![Foreground strokes, subtractive strokes and edge sampling](./assets/strokes.svg)

3. Extend the span below the Layer viewer to cover the shot. Step outward from the base frame in each direction with **Page Down / Page Up**. At the first error, paint just the missing or unwanted patch before continuing.

4. Hold the Roto Brush icon and choose **Refine Edge Tool**. Brush across the edge, including both foreground and background pixels. Under **Roto Brush Matte**, increase **Reduce Chatter** for flicker and lower it if the matte lags.

5. Set the work area to the required range. Click **Freeze** at the bottom of **Layer** to cache segmentation. Click again to unfreeze before changing strokes.

![Corrections propagate away from the base frame within the frozen work area](./assets/span.svg)
