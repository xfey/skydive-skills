---
name: powertoys-zones-drag
title: "用鼠标贴靠和跨区放置窗口"
description: "决定拖动时何时显示放置目标，以及窗口如何覆盖多个分区。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["FancyZones", "Shift 拖动", "跨区"]
sources:
  - title: "FancyZones · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/fancyzones"
---

# 用鼠标贴靠和跨区放置窗口

决定拖动时何时显示放置目标，以及窗口如何覆盖多个分区。

1. 在 **PowerToys 设置 > FancyZones** 中保留拖动时按住 **Shift** 激活区域的选项。拖动标题栏并按住 **Shift**，直到目标分区亮起。

2. 启用**使用非主鼠标按钮切换区域激活**后，按住左键拖动时单击右键可切换分区叠层。

3. 两个激活选项都关闭时，拖动即显示分区。悬停在公共边缘可同时点亮两区，在布局编辑器调整突出显示相邻区域的距离。

![显示分区 — Shift + 拖动 → 扩展 — 按住 Ctrl → 松开鼠标 — 最小外接矩形](./assets/diagram.svg)

4. 首个区域亮起后再按住 **Ctrl** 拖过其他区域。也可启用鼠标中键切换跨区选择。

5. 在选区内松开拖动键。窗口占据包围选区的最小矩形，非矩形选区的空隙也会被覆盖。
