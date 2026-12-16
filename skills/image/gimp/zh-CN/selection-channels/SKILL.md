---
name: gimp-selection-channels
title: "保存选区与通道运算"
description: "储存柔边选区，组合选区时保留原有灰度。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["保存到通道", "通道", "选区蒙版", "交集", "选区路径"]
sources:
  - title: "GIMP 3.0 — Save to Channel"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-selection-to-channel.html"
  - title: "GIMP 3.0 — Channels Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-channel-dialog.html"
---

# 保存选区与通道运算

保存的选区是图像中的灰度通道。白色表示全选，黑色表示未选。

`选择 > 保存到通道`

1. 打开`窗口 > 可停靠对话框 > 通道`，重命名颜色分量下方的新条目。
2. 切换眼睛图标查看叠色。选中这一行后，绘画目标会变成通道本身。
3. 右击已存通道，选择**通道到选区**恢复灰度权重。

![选区权重 · 保存通道 · 交集](./assets/diagram.svg)

4. 用同一菜单的添加、减去或相交命令与当前选区组合。已存通道保持原样。
5. 绘画前点回图层缩略图。保存为 XCF 才能在下次打开时继续使用命名通道。
