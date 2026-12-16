---
name: affinity-designer-knife-cuts
title: "刀具划切、剪刀切割与自动闭合"
description: "将所选形状切成片段，或在精确位置断开路径。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["徒手", "直线", "剪刀切割", "刀具工具", "自动闭合"]
sources:
  - title: "Affinity Designer 2 · 刀具工具"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Tools/tools_knife.html"
  - title: "Affinity Designer 2 · 切割对象"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/cutting.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 刀具划切、剪刀切割与自动闭合

将所选形状切成片段，或在精确位置断开路径。

1. 选中目标，用**刀具工具 (K)** 拖过边界。默认徒手切割，开启**稳定器**可过滤指针抖动，使用**平滑度**调整切线。

2. 拖动前启用**直线**，按住 **Shift** 以 45° 为步长切割。徒手切割途中按住 **Control**（Windows 按住鼠标右键）可暂时改画直线，松开恢复徒手。

![刀具划切、剪刀切割与自动闭合 · 徒手 · 直线 · 剪刀切割](./assets/controls.svg)

3. 封闭切口可用**自动闭合**。**靠近**和**远离**控制收笔与起点的捕捉距离。**始终闭合**在任何距离连接首尾。开放切线用**关闭**。

4. 单击节点或区段执行剪刀切割。开放曲线可断成同层的多条子路径。执行**图层 > 几何 > 分离曲线**，按 **V** 分别移动片段。
