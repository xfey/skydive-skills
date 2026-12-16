---
name: fusion-selection-depth
title: "选择过滤器、深度与窗交"
description: "选取遮挡后的面及其所属零部件，控制选框包含的对象。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["选择过滤器", "穿透选择", "深度"]
sources:
  - title: "Autodesk Fusion · 选择对象"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-SELECT-OBJECTS.htm"
  - title: "Autodesk Fusion · 通过选择模式选择多个对象"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-SELECTION-MODES.htm"
  - title: "Autodesk Fusion · 使用选择过滤器"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-SELECTION-FILTERS.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 选择过滤器、深度与窗交

在**选择 → 选择过滤器**中限定可选类型，例如**实体面**或**草图曲线**。

- **选择优先级**可优先选取零部件等特定类别。若无法点选单条边，在**选择过滤器**中恢复**全选**。

- 在对象重叠处按住鼠标左键。在**深度**中从前往后逐项悬停，或在**父项**中从面向上找到所属实体或零部件。

![选择边界](./assets/controls.svg)

- 按 **1** 切至**窗口**，按 **2** 切至**自由造型**。从左向右拖动仅选完全包围的对象，从右向左拖动包括相交对象。按 **3** 沿鼠标轨迹着色选择。

- **选择过滤器 → 穿透选择**使窗口和自由造型选择包含被遮挡对象。取消勾选后只选可见几何图元。
