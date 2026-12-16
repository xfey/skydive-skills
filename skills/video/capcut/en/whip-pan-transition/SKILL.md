---
name: capcut-whip-pan-transition
title: "Whip pan transitions with paired X keyframes"
description: "Accelerate the outgoing image and brake the incoming one with matched horizontal motion and a short blur."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [whip pan, directional blur, Position, transition, keyframes]
sources:
  - title: "How to Add Keyframes in CapCut PC (2025) – Complete Guide"
    url: "https://www.capcut.com/resource/how-to-add-keyframes-in-capcut"
  - title: "CAPCUT PC EDITING: How to Use Whip Pan Directional Blur Transitions in CapCut PC · TONGTIPS"
    url: "https://www.youtube.com/watch?v=EDPvfDqv4OA"
  - title: "剪映‖關鍵幀～運鏡‖怎樣用剪映關鍵幀做鏡頭拉動‖畫面推進拉遠【剪映專業版24】 · 鑫創知識庫"
    url: "https://www.youtube.com/watch?v=eUs9_wNy974"
---

# Whip pan transitions with paired X keyframes

For a rightward pan, move both images left. End the outgoing shot with a negative X offset and start the incoming shot with a positive one. Reverse both signs for a leftward pan.

1. Cut two centered 1920 × 1080 clips together. In `Video > Basic > Transform` set both to **120% Scale**. This leaves 192 px horizontal travel on either side.

2. Counting from B’s first frame as zero, keyframe **Position X** on A at frames **−6, −3, −1** to **0, −35, −175**. Keep Y fixed.

![Outgoing and incoming X curves separated by the cut](./assets/curve.svg)

3. On B set **+175, +35, 0** at frames **0, 2, 5**. Reversing only B’s signs would make the move bounce back.

4. For directional blur, search `Effects > Video effects` for a horizontal blur and center a four-frame strip on the cut. Shorten it if static frames soften.
