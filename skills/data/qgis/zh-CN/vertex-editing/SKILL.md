---
name: qgis-vertex-editing
title: "顶点工具范围、共享顶点与编辑缓冲区"
description: "移动、插入或删除顶点，并保持重合边界相连。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["移动", "插入", "拓扑编辑", "切换编辑模式", "顶点工具 (当前图层)"]
sources:
  - title: "QGIS 3.44 · 编辑矢量要素"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/editing_geometry_attributes.html#vertex-tool"
---

# 顶点工具范围、共享顶点与编辑缓冲区

顶点修改先进入图层编辑缓冲区，可保存或放弃。

1. 激活可写图层，选 **图层 → 切换编辑模式**。在数字化工具栏展开顶点工具，选 **顶点工具 (当前图层)** 限定拾取，或选 **顶点工具 (所有图层)** 处理其他可编辑层。

2. 单击顶点，移动指针后再单击落点。单击线段可移动两端。按住 **Shift** 双击边就地插点，或单击虚拟中点后另选落点。

![顶点操作](./assets/controls.svg)

3. 右键要素将其绑定到 **顶点编辑器**。选择行可高亮相应顶点，直接输入 X、Y 或已有的 Z、M 值。

4. 拉框选顶点后按 **Delete** 删除。移动共边前在捕捉工具栏启用 **拓扑编辑**，让可编辑的相邻重合边界一起更新。

5. 按 **⌘Z**（**Ctrl+Z**）撤销未保存的修改。**图层 → 保存图层编辑** 提交缓冲区并保持编辑模式。再次切换编辑模式可结束。
