---
name: unity-layout-sizing
title: "Layout Groups, flexible size and Content Size Fitter"
description: "Allocate available space in order and resolve competing drivers on a Rect Transform."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["uGUI", "Layout Group", "Layout Element", "Content Size Fitter"]
sources:
  - title: "uGUI 2.0 · Horizontal Layout Group"
    url: "https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/script-HorizontalLayoutGroup.html"
  - title: "uGUI 2.0 · Content Size Fitter"
    url: "https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/script-ContentSizeFitter.html"
  - title: "uGUI 2.0 · Making UI elements fit the size of their content"
    url: "https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/HOWTO-UIFitContentSize.html"
---

# Layout Groups, flexible size and Content Size Fitter

**Inspector → Add Component → Layout → Horizontal Layout Group**

Allocate available space in order and resolve competing drivers on a Rect Transform.

- Use Vertical Layout Group for a column. Set Padding around children and Spacing between them.

- Enable **Control Child Size** on the managed axis. A child **Layout Element** can override Min, Preferred and Flexible sizes independently.

- The group allocates minimums first, grows toward preferred sizes, then shares excess according to flexible weights.

![Padding Reserve edges · Preferred Child sizes · Flexible 1 to 2](./assets/controls.svg)

- Disable **Child Force Expand** to let zero-flex items stay at preferred size. With weights 1 and 2, 90 spare units split into 30 and 60.

- For a self-sizing column put **Content Size Fitter** on the group container. Choose **Vertical Fit → Preferred Size** and leave Horizontal Fit unconstrained.

- Keep a single size driver per axis. If the parent controls width, specify the child's preferred width with Layout Element instead of driving it with another fitter.
