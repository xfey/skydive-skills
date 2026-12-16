---
name: powerpoint-smartart-shapes
title: "SmartArt 层级与转换为形状"
description: "先用大纲级别控制图示结构，再分离自动生成的形状。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [SmartArt 设计, 文本窗格, 升级, 降级, 转换为形状]
sources:
  - title: "从头开始创建 SmartArt 图形 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/graphics-visuals/create-a-smartart-graphic-from-scratch"
  - title: "使用 SmartArt 在 Office 中创建组织结构图 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/graphics-visuals/create-an-organization-chart-in-office-by-using-smartart"
  - title: "Adding Shapes to Existing SmartArt Graphics in PowerPoint 2016 for Windows | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/chartsdiagrams/2016/add-new-shapes-smartart.html"
---

# SmartArt 层级与转换为形状

用`插入 > SmartArt`选层次结构版式。打开`SmartArt 设计 > 文本窗格`。每个顶级条目映射为版式支持的节点或同级项。

1. 回车新建同级项。Tab 降为前一项的下级，Shift+Tab 升一级。**在前面添加形状**和**在后面添加形状**插入同级项，支持时用**在下方添加形状**创建子项。

2. 仍可编辑大纲时切换**布局**。窗格出现红叉表示当前布局无法显示相应内容，可换用容纳更多项目的布局。

![文本窗格 (降级)，层次结构 (自动布局)，转换为形状 (独立对象)](./assets/smartart-shapes.svg)

3. 按 ⌘D（Windows 为 Ctrl+D）复制图形。选择`SmartArt 设计 > 转换 > 转换为形状`或右键菜单中的同名命令。Mac 可能直接显示**转换为形状**。

4. 按 ⌘⌥⇧G（Windows 为 Ctrl+Shift+G）取消组合，分别移动连接符和节点。转换后失去自动排版和 SmartArt 文本窗格。
