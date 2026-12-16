---
name: ableton-live-rack-macros
title: "宏控制范围、Variation 与随机化"
description: "把多个参数映射到同一旋钮，反向联动部分参数，调用快照或随机调整。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["宏控制", "Variation", "随机化"]
sources:
  - title: "Ableton · Live 12 · 乐器机架、鼓机架与效果器机架"
    url: "https://www.ableton.com/zh-cn/live-manual/12/instrument-drum-and-effect-racks/#using-the-macro-controls"
---

# 宏控制范围、Variation 与随机化

机架最多可显示 **16** 个宏控制。共用宏控制的各参数仍有独立的映射范围。

1. 展开宏控制，开启 `Map`，点击装置参数，再点击目标旋钮下方的 `Map`。重复操作添加其他目标。

2. 在映射浏览器设置最小值和最大值。最小值高于最大值时参数反向变化。退出映射模式后转动旋钮。

3. 打开宏控制 Variation 面板，点击 `New` 保存当前数值。三角按钮调用已有状态，相机按钮用当前值覆盖该状态。

![一个宏控制驱动多个目标](./assets/diagram.svg)

4. 点击 `Rand` 随机改变可参与的宏控制。右键单击旋钮选择【使此宏参数不受随机影响】可保留该值。

5. Variation 另有独立的排除设置。右键选择【使此宏参数不受 Variation 影响】，切换快照时该演奏参数会保留。
