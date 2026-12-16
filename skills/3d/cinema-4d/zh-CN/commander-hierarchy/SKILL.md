---
name: cinema-4d-commander-hierarchy
title: "命令行与对象管理器的层级插入快捷键"
description: "创建对象时用修饰键直接确定父子关系，省去拖动层级的步骤。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["命令行", "对象管理器", "生成器", "变形器"]
sources:
  - title: "Cinema 4D 2026 · The Commander"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Commander.html"
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
  - title: "Cinema 4D 2026 · Deformer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5460.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 命令行与对象管理器的层级插入快捷键

创建对象时用修饰键直接确定父子关系，省去拖动层级的步骤。

- 在目标管理器内按 **⇧C**。命令行按当前环境排序，空格表示同时匹配，竖线表示任选其一。用方向键选中，回车执行。

- 在**对象管理器**（⇧F1）选中网格，**⌥+单击**（Windows **Alt+单击**）细分曲面图标，以生成器作为父级。选中子级时按 **Q** 切换父级生成器。

![⌥ + 单击 (Alt + 单击 · 父级) · ⇧ + 单击 (子级) · ⌘ + 单击 (Ctrl + 单击 · 同级)](./assets/controls.svg)

- **⇧+单击**弯曲图标，将变形器作为子级对齐到所选对象。弯曲方向取决于变形器局部轴，可旋转控制框调整。

- **⌘+单击**（Windows **Ctrl+单击**）创建同级对象。中键单击一行可选中整个分支，**⌥G**（Windows **Alt+G**）将所选对象编组到空对象下。
