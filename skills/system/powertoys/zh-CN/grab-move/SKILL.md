---
name: powertoys-grab-move
title: "在窗口内部抓取、移动和调整大小"
description: "用拖动起点决定调整哪条边，并为特定应用保留修饰键。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["抓取和移动", "修饰键", "调整大小"]
sources:
  - title: "抓取和移动 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/grab-and-move"
---

# 在窗口内部抓取、移动和调整大小

用拖动起点决定调整哪条边，并为特定应用保留修饰键。

1. 启用 **PowerToys 设置 > 抓取和移动**。按住 **Alt** 在窗口内任意位置左键拖动即可移动。激活修饰键也可改为 **Win**。

2. 开启用修饰键调整窗口大小。**Alt+右键拖动** 调整最靠近起点的边或角。

3. 若版本提供对侧边缘修饰键选项，可按 **Alt+Ctrl** 配合任一鼠标键拖动来调整对边。若与输入法切换冲突，可把附加键改为 **Shift** 或禁用该手势。

![移动 — Alt + 左键拖动 → 最近边缘 — Alt + 右键拖动 → 对侧边缘 — Alt + Ctrl + 拖动](./assets/diagram.svg)

4. 打开显示窗口几何信息的选项查看位置与尺寸。松键时若弹出菜单，可禁用拖动后的 Alt 菜单激活。

5. **排除的应用**保护指定窗口免受移动。修饰键排除列表则让前台应用接收原按键。每行填写一个名称。
