---
name: sketchup-rotate-array
title: "旋转轴与环形复制阵列"
description: "指定任意转轴，按角度重复或等分扇区，避免首尾重叠。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["旋转", "环形阵列", "量角器", "复制"]
sources:
  - title: "SketchUp · 翻转、镜像、旋转和阵列"
    url: "https://help.sketchup.com/zh-cn/sketchup/flipping-mirroring-rotating-and-arrays"
  - title: "SketchUp · Using the Measurements Box"
    url: "https://help.sketchup.com/zh-cn/using-measurements-box"
  - title: "SketchUp · 速查卡"
    url: "https://help.sketchup.com/zh-cn/quick-reference-cards"
---

# 旋转轴与环形复制阵列

**工具 → 旋转**（`Q`）显示量角器。先选对象。悬停在面上按住 **Shift** 锁定方向，或按 **↑** 以竖直方向为转轴。

- 单击中心，再单击零度参考射线上的点。转动后输入 `30` 即转 30°。要绕铰线转动，先从一端沿轴拖动，再定参考射线。

- 完成旋转前点按 **⌥**（Windows **Ctrl**）开启复制。首个副本确定角度和方向，旋转中心可在对象外。

![30° × 11  ·  整圈 · 90° / 3  ·  扇区](./assets/controls.svg)

- 整圈 **N** 个位置时，步角为 **360° ÷ N**，复制 **N − 1** 个。步角 30° 时输入 `*11` 或 `x11`（也可用 `11x`）得到 12 个位置。第十二个副本会与原件重叠。

- 局部阵列先把首个副本转至终止角，如 90°。输入 `/3`（也可用 `3/`）并确认，在 30° 和 60° 处补入两个副本。

- 旋转复制会连同对象的局部坐标轴一起转动。要统一修改形状，阵列前把原件制作成组件。
