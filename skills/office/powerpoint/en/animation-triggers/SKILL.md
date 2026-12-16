---
name: powerpoint-animation-triggers
title: "Object triggers and independent click sequences"
description: "Bind an effect to a particular hit target and run several effects from one click."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Trigger, On Click of, Animation Pane, Selection Pane]
sources:
  - title: "Trigger an animation effect | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/trigger-an-animation-effect"
  - title: "Apply multiple animation effects to one object | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/apply-multiple-animation-effects-to-one-object"
  - title: "触发器和超链接应用PPT教程 - 优品PPT"
    url: "https://www.ypppt.com/article/2017/4355.html"
---

# Object triggers and independent click sequences

Name the clickable shape and animated object in **Selection Pane**. Select the animated object first and apply an entrance or emphasis effect.

1. Select its effect in `Animations > Animation Pane`. Choose `Animations > Trigger > On Click` on Mac (Windows **On Click of**) and pick the clickable shape’s name. On Mac, triggers require a Microsoft 365 subscription.

2. The pane places the effect under a trigger heading. An ordinary **On Click** row in the main sequence responds to the next advance command anywhere.

![Trigger · Entrance · Emphasis](./assets/animation-triggers.svg)

3. Assign another effect to the same trigger. Set the second to **With Previous** for parallel playback or **After Previous** to chain without a second click.

4. Test in Slide Show. A higher shape can intercept the click. For a transparent hit area, use a solid fill at 100% transparency and no outline so the interior remains clickable.
