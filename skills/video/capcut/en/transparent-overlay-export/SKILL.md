---
name: capcut-transparent-overlay-export
title: "Transparent video export and alpha verification"
description: "Isolate an animated graphic, use an alpha-capable export when offered and test its edges over two backgrounds."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [alpha channel, transparency, MOV, overlay, export]
sources:
  - title: "CapCut PC: Export Video with Transparent Background (Alpha Channel) · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=E0Qa7xsNaqU"
  - title: "How to Export Transparent Video in CapCut PC | MOV Format (2026 Step by Step Guide) · Claritics"
    url: "https://www.youtube.com/watch?v=og1ohhJ2ZZ0"
  - title: "剪映三個常用小技巧‖一鍵輸出透明影片 圖片‖給每段文字分別添加不同特效‖剪映製作純色背景 · 鑫創知識庫"
    url: "https://www.youtube.com/watch?v=TPmgyTaujLQ"
---

# Transparent video export and alpha verification

**MOV** is a container. Transparency requires both a compatible codec and an export path that writes alpha. The available combinations vary by build and platform.

1. In a project copy hide the backing video, solid fills and any **Canvas** background. Leave only the animated title or cutout visible. Trim the range with **I** and **O**.

2. Open `Export > Video` and inspect `Format > MOV` and **Codec**. Use an explicit alpha or transparent-background option if available, such as **ProRes 4444** with alpha where offered.

![Checkerboard schematic and two contrasting playback tests](./assets/comparison.svg)

3. Import a short test above a light solid followed by a dark one. Both must show through the empty areas. A black player background alone cannot tell you whether alpha survived.

4. If the build offers only opaque output, reuse the compound inside a duplicate project. For hard-edged graphics a contrasting solid plus **Chroma key** in the receiving edit is a fallback. Soft shadows lose fidelity that way.
