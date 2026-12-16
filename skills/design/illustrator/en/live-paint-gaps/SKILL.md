---
name: illustrator-live-paint-gaps
title: "Live Paint: gap detection, face fills and path closure"
description: "Live Paint Gap Options control where paint stops and when to turn virtual closures into actual paths."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Live Paint, Gap Options, Live Paint Bucket, faces]
sources:
  - title: "Create Live Paint groups"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/learn-painting-basics/create-live-paint-groups.html"
  - title: "Paint with the Live Paint Bucket tool"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/learn-painting-basics/paint-with-the-live-paint-bucket-tool.html"
  - title: "Find and close gaps in Live Paint groups"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/learn-painting-basics/find-and-close-gaps-in-live-paint-groups.html"
---

# Live Paint: gap detection, face fills and path closure

Faces are regions bounded by edges in a Live Paint group. A small opening can connect two otherwise separate faces.

1. **Create.** Select the paths and choose `Object > Live Paint > Make`. Hover with **Live Paint Bucket (K)**. A single highlight across a divider indicates a connected region.
2. **Locate openings.** In `Object > Live Paint > Gap Options` enable **Gap Detection**. Choose `View > Show Live Paint Gaps` to see the gaps recognized under the current settings.

![Find the open divider · Two regions share one fill · Gap at the top junction](./assets/setup.svg)

3. **Set tolerance.** Start with **Paint Stops At > Small Gaps**. Use **Custom Gaps** just above the unwanted gap width. A larger threshold can seal intentional openings.
4. **Paint faces.** With **K**, use the arrow keys to change swatches. Click one face or drag through several to apply the same color.
5. **Commit boundaries.** Detection alone leaves the source open. **Close Gaps With Paths** adds unpainted edges. `Object > Live Paint > Expand` converts the group to separate fills and strokes.

![Gap detection and face fills · Bridge the short gap · Fill each face independently](./assets/result.svg)
