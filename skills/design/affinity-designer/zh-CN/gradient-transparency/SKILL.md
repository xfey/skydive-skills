---
name: affinity-designer-gradient-transparency
title: "透明度路径与不透明度止停位"
description: "独立于渐变颜色为整个对象设置渐隐效果。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["线性", "椭圆形", "逆向渐变", "透明度工具"]
sources:
  - title: "Affinity Designer 2 · 透明度工具"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Tools/tools_transparency.html"
  - title: "Affinity Designer 2 · 透明度编辑"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Clr/transparencyEditor.html"
  - title: "Affinity Designer 2 · 透明度"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Clr/transparency.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 透明度路径与不透明度止停位

独立于渐变颜色为整个对象设置渐隐效果。

1. 在 Designer 角色选中对象，用**透明度工具 (Y)** 在其上拖动。从实色到棋盘格的路径同时控制填充与笔画。颜色止停位仍可用**渐变工具 (G)** 编辑。

2. 用**类型**选择渐隐形状。**线性**沿单轴变化。**椭圆形**可分别调整半径，启用**保持填充纵横比**后联动。**径向**和**锥形**分别按距离和角度变化。

![透明度路径与不透明度止停位 · 线性 · 椭圆形 · 逆向渐变](./assets/controls.svg)

3. 单击透明度色块，设置每个止停位的**位置**和**不透明度**。0% 使该处消失，100% 保留原有不透明度。**中点**调整到下一止停位之间的分布。

4. 用**逆向渐变**交换渐隐方向。要统一透明度，先选**类型 > 无**，再调**颜色**或**样本条**面板的**不透明度**。
