---
name: powertoys-palette-dock
title: "按显示器排列命令面板工具栏"
description: "将启动项和实时指标固定到屏幕边缘，为每个显示器安排独立布局。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["命令面板工具栏", "工具栏", "性能监视器"]
sources:
  - title: "命令面板工具栏 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/command-palette/dock"
  - title: "命令面板 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/command-palette/overview"
---

# 按显示器排列命令面板工具栏

将启动项和实时指标固定到屏幕边缘，为每个显示器安排独立布局。

1. 按 **Win+Alt+Space**，在**设置 > 工具栏**（Dock）中启用工具栏。在监视器设置中选择边缘，左右边缘会纵向排列。

2. 右键选择**固定到工具栏**。可单独固定性能监视器的指标以显示实时读数。主页固定项独立管理。

3. 右键单击背景，选择**编辑工具栏**。用起始、中间或末尾区域的 **+** 添加项目，再跨区域或跨屏拖动。

![起始 — 启动项 → 中间 — 自定义固定项 → 末尾 — 实时指标](./assets/diagram.svg)

4. 选择**保存**或**放弃**。新显示器会先复制主屏布局，之后可独立编辑。

5. 按 **Win+Alt+J** 聚焦或显示工具栏。重复按键前进，加按 **Shift** 后退。启用在所有工具栏间循环可跨屏导航。
