---
name: affinity-designer-shape-builder
title: "形状构建器的区域与清理"
description: "合并、删除或复制选定区域，并控制残留的几何形状。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["添加", "删除", "创建", "形状构建器工具", "清理"]
sources:
  - title: "Affinity Designer 2 · 形状构建器工具"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Tools/tools_shapeBuilder.html"
  - title: "Affinity Designer 2 · 通过构建形状添加对象"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/join_shapeBuilder.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 形状构建器的区域与清理

合并、删除或复制选定区域，并控制残留的几何形状。

1. 预选相交路径并启用**形状构建器工具 (S)**。未预选**操作**时，在**拖动方法**中选徒手线、直线或选取框标记区域。斜线标出候选区域。

2. **添加**用合并形状替换涉及的几何，**删除**移除标记区域，**创建**生成新形状并保留原对象。数字小键盘快捷键依次为 `+`、`-` 和 `*`。

![形状构建器的区域与清理 · 添加 · 删除 · 创建](./assets/controls.svg)

3. 先选操作即可在每次拖动结束时立即执行。按住 **⌥**（**Alt**）拖动可删除。**使用第一个选定区域的样式**继承起始区域的填充、笔画和特效。

4. **清理**中的**内部曲线**移除伸入区域的部分，**连接曲线**清除跨界开放路径。**所有未使用的几何**还会删除外部未用形状。选**无**保留剩余路径。
