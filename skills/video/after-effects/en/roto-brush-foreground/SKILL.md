---
name: after-effects-roto-brush-foreground
title: "Isolate moving hair and hands with Roto Brush 3"
description: "Correct propagation at the first drifting frame, refine fine edges and freeze the foreground for a title composite."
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

# Isolate moving hair and hands with Roto Brush 3

Duplicate the shot with **Cmd+D** (Windows **Ctrl+D**). Place a title between the two copies. The upper copy will hide only the part of the title behind the subject.

1. Match the composition frame rate to the footage and set resolution to **Full**. Double-click the top copy to open **Layer**. Pick a sharp frame where the arms separate from the torso.
2. Select **Roto Brush Tool** with **Option+W** (Windows **Alt+W**). Draw a green stroke inside the subject. In **Effect Controls > Roto Brush & Refine Edge** set **Version 3.0**. **Option-drag** (Windows **Alt-drag**) red strokes inside gaps to remove background.

![Positive strokes inside the figure, negative strokes inside gaps and a narrow hair pass](./assets/strokes.svg)

3. Extend the span below the Layer viewer to cover the shot. Step outward from the base frame in each direction with **Page Down / Page Up**. At the first error, paint just the missing or unwanted patch before continuing.
4. Hold the Roto Brush icon and choose **Refine Edge Tool**. Brush across the hair boundary, covering strands and nearby background. In **Roto Brush Matte** increase **Reduce Chatter** until flicker stops. Back off if fingers lag.
5. Set the work area to the required range. Click **Freeze** at the bottom of **Layer** to cache segmentation. Click again to unfreeze before changing strokes.

![Corrections propagate away from the base frame within the frozen work area](./assets/span.svg)
