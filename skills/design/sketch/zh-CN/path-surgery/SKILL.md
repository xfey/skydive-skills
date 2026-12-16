---
name: sketch-path-surgery
title: "开放路径、剪刀与连接"
description: "移除指定线段，重连端点并反转路径箭头方向。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["剪刀", "打开路径", "闭合路径", "连接", "反转方向"]
sources:
  - title: "Vector editing"
    url: "https://www.sketch.com/docs/designing/vector-editing/"
  - title: "Editing shapes"
    url: "https://www.sketch.com/docs/designing/shapes/editing-shapes/"
---

# 开放路径、剪刀与连接

按 **V** 放置锚点。回到起点前按 **Return** 结束可保留开放路径。重新进入编辑可从任一端继续。

- 在锚点编辑中用 **Layer → Path → Close Path** 连接首尾。对闭合形状用 **Open Path** 解除闭合。

- 在 **Settings → Layers** 设置点击另一端点时的行为，可选择选中该点或闭合路径。

![剪掉一段后出现两个端点，可用 Close Path 重新连接](./assets/path-surgery.svg)

- 要精确剪开，选形状后用 **Layer → Path → Scissors**，点击要移除的线段。只剪一小段时，先加点标出两端。

- 选中至少两条开放路径再用 **Layer → Path → Join**。最底层路径保持原位，上层路径可能移动以便接合。

- **Layer → Path → Reverse Order** 交换首尾，终点箭头随之换向，继续绘制时的接点也会改变。
