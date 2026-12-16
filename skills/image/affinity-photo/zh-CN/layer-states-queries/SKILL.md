---
name: affinity-photo-layer-states-queries
title: "图层状态与条件查询"
description: "恢复可见性与特效，或按图层名称、标记、类型和锁定状态动态查询。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["图层状态", "查询", "正则表达式", "范围", "图层名称", "显示"]
sources:
  - title: "Affinity Photo 2 · 图层状态"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/LayerOperations/layerStates.html"
  - title: "Affinity Photo 2 · 状态面板"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Panels/statesPanel.html"
---

# 图层状态与条件查询

恢复可见性与特效，或按图层名称、标记、类型和锁定状态动态查询。

1. 打开 **窗口 > 状态**。将 **范围** 设为 **文档** 或图层面板的 **选取项**。记录和调用状态时都受此范围限制。

2. 设置图层和特效的可见性后，单击 **添加新的捕获状态**。在 **状态选项** 中分别启用 **可见性更改** 和 **效果更改**，再单击 **应用**。

![图层状态与条件查询 · 范围 · 图层名称 · 显示](./assets/controls.svg)

3. **更新** 只重录范围内原先已捕获的图层。图层集合会变化时，选 **添加新查询**。启用的标记、类型、名称和锁定条件须全部满足。

4. 在 **图层名称** 启用 **正则表达式**，输入 `^FX` 匹配前缀。**选择** 只选中匹配项，**显示** 或 **隐藏** 改变其可见性，勾选 **并显示/隐藏其他** 使其余项采用相反的可见性。
