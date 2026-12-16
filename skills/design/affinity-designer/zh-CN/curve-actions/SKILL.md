---
name: affinity-designer-curve-actions
title: "连接、闭合、断开与逆向曲线"
description: "调整端点和路径方向，控制多条曲线所在的图层。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["连接曲线", "闭合曲线", "断开曲线", "逆向曲线"]
sources:
  - title: "Affinity Designer 2 · 编辑曲线和形状"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/CurvesShapes/edit_linesAndShapes.html"
  - title: "Affinity Designer 2 · 节点工具"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Tools/tools_node.html"
  - title: "Affinity Designer 2 · 绘制曲线和形状"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/CurvesShapes/draw_linesAndShapes.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 连接、闭合、断开与逆向曲线

调整端点和路径方向，控制多条曲线所在的图层。

1. 用**节点工具 (A)** 按 **Shift** 选中两条开放曲线。先将待接端点吸附重合，再单击**操作 > 连接曲线**。若端点间仍有间隙，将生成连接段。

2. **闭合曲线**连接同一路径的首尾。选中节点并使用**断开曲线**可从该点打开路径，拖开重合端点之一即可看见断口。

![连接、闭合、断开与逆向曲线 · 连接曲线 · 闭合曲线 · 断开曲线](./assets/controls.svg)

3. 在上下文工具栏开启**视图 > 显示方向**。红色标出通向终点的区段。**逆向曲线**改变方向，也会改变**节点后拆分曲线**所平分的区段。

4. 用**图层 > 几何 > 合并曲线**把独立路径放在同一图层中，端点保持分离。**分离曲线**可将各路径还原到独立图层。
