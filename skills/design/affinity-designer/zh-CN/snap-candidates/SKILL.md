---
name: affinity-designer-snap-candidates
title: "吸附候选与目标范围"
description: "限定参与吸附的对象，调整屏幕容差，区分几何与边界框目标。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["候选列表", "边界框", "对象几何", "吸附"]
sources:
  - title: "Affinity Designer 2 · 吸附"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/DesignAids/snapping.html"
  - title: "Affinity Designer 2 · 设计辅助与画板"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Artboards/artboards_designAids.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 吸附候选与目标范围

限定参与吸附的对象，调整屏幕容差，区分几何与边界框目标。

1. 选择**视图 > 吸附**或打开工具栏的**吸附**弹出菜单。按 `;` 切换吸附。**屏幕容差**决定屏幕上的捕捉距离，相邻目标过密时可调小。

2. 将**候选**设为**候选列表**，悬停在对象上将其纳入。开启**显示吸附候选**可见紫色光晕。达到**最大**数量后，最早加入的对象先退出。

![吸附候选与目标范围 · 候选列表 · 边界框 · 对象几何](./assets/controls.svg)

3. **直接图层和子图层**将范围限制在当前图层及其下级。**所有图层**可扩大范围。右键单击**图层**面板中的图层，选择**从吸附排除**即可忽略它。

4. 对齐外接范围用**吸附到对象边界框**，捕捉特征点用**吸附到形状关键点**，贴合路径用**吸附到对象几何**。定位时按住 **⌥**（**Alt**）暂时忽略吸附。
