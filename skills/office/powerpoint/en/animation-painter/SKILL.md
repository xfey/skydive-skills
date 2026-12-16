---
name: powerpoint-animation-painter
title: "Animation Painter and paragraph builds"
description: "Build reusable text animation sequences and copy timing without copying text formatting."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Animation Painter, By Paragraph, By Letter, Text Animations]
sources:
  - title: "Use keyboard shortcuts to create PowerPoint presentations | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/powerpoint/use-keyboard-shortcuts-to-create-powerpoint-presentations"
  - title: "Animate or make words appear one line at a time in PowerPoint | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/animate-or-make-words-appear-one-line-at-a-time-in-powerpoint"
---

# Animation Painter and paragraph builds

Select a text box border and choose `Animations > Fade > Effect Options > By Paragraph`. Return creates a new paragraph. Shift+Return (Windows Shift+Enter) keeps a line inside its current step.

1. For finer granularity open **Animation Pane > Text Animations** on Mac (Windows effect menu > **Effect Options > Effect > Animate text**). Pick **By word** or **By letter** and set the interval.

2. Select the source object, click `Animations > Animation Painter`, then click another object’s border. The target keeps its own text and appearance but receives the source effects and timing.

![By Paragraph · Animation Painter · Target](./assets/animation-painter.svg)

3. Double-click **Animation Painter** for successive targets. Esc releases it. For keyboard transfer use ⌘⌥⇧C then ⌘⌥⇧V (Windows Alt+Shift+C then Alt+Shift+V).

4. Expand the target in **Animation Pane**. Its paragraph count determines the available steps. Change individual **Start** settings there.
