---
name: affinity-designer-vector-flood-fill
title: "矢量整体填充与填充堆叠"
description: "在相交区域生成可编辑形状，并设置多次填充的叠加方式。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["内部", "之间", "添加到顶部", "矢量整体填充工具", "智能再填充"]
sources:
  - title: "Affinity Designer 2 · 矢量整体填充工具"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Tools/tools_vectorFloodFill.html"
  - title: "Affinity Designer 2 · 整体填充区域"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/floodingAreas.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 矢量整体填充与填充堆叠

在相交区域生成可编辑形状，并设置多次填充的叠加方式。

1. 在 Designer 角色中预选相交形状或曲线，启用**矢量整体填充工具 (R)**。选择样本条，按 **⌥**（**Alt**）单击已选区域采集填充，或选**设置位图填充**。

2. 单击封闭区域或拖过多个区域。未预选时单击可为整个对象换色。**填充至可见边界**允许填充跨过交叠形成的内部分界。

![矢量整体填充与填充堆叠 · 内部 · 之间 · 添加到顶部](./assets/controls.svg)

3. **插入模式 > 内部**尽量嵌套新形状，**之间**插在目标与其上方形状之间。位图的**最大适应**铺满区域，**最小适应**完整显示，**拉伸**可改变比例。

4. **填充模式 > 添加到顶部**在**外观**面板堆叠填充。**智能再填充**防止同一纹理重复叠加。**剔除**替换当前填充。
