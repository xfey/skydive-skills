---
name: illustrator-live-paint-gaps
title: "Color open linework without leaking across gaps"
description: "Detect tiny gaps, isolate paintable faces and convert temporary gap closures into real paths."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Live Paint, Gap Options, faces, illustration]
sources:
  - title: "Create Live Paint groups"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/learn-painting-basics/create-live-paint-groups.html"
  - title: "Paint with the Live Paint Bucket tool"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/learn-painting-basics/paint-with-the-live-paint-bucket-tool.html"
  - title: "Find and close gaps in Live Paint groups"
    url: "https://helpx.adobe.com/illustrator/desktop/paint-and-fill/learn-painting-basics/find-and-close-gaps-in-live-paint-groups.html"
---

# Color open linework without leaking across gaps

A stained-glass drawing can use crossing strokes as boundaries even when the panels have no closed paths of their own.

1. Select the outer frame and all dividers. Choose `Object > Live Paint > Make` and hover with **Live Paint Bucket (K)**. Two panes highlighted together indicate a leak.
2. Choose `View > Show Live Paint Gaps`. With the group selected open `Object > Live Paint > Gap Options` and enable **Gap Detection**.

![Find the open divider · Two faces share one fill · Gap at the top junction](./assets/setup.svg)

3. Start with **Paint Stops At > Small Gaps**. Use **Custom Gaps** just above the accidental gap width if needed. A large threshold can seal a deliberate opening.
4. With **K** use the arrow keys to step through swatches. Click a face to fill it or drag across several panes for one continuous color.
5. Use **Close Gaps With Paths** in **Gap Options** to add actual unpainted edges. For separate filled shapes choose `Object > Live Paint > Expand` on a copy.

![Control the paint boundary · Bridge the short gap · Fill each pane independently](./assets/result.svg)
