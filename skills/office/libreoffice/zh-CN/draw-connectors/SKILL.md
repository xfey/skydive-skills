---
name: libreoffice-draw-connectors
title: "连接符布线与端点吸附"
description: "让线条随形状移动，调整直角连接线路径。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "连接符", "粘结点", "布线"]
sources:
  - title: "创建流程图"
    url: "https://help.libreoffice.org/latest/zh-CN/text/simpress/guide/orgchart.html"
  - title: "连接符"
    url: "https://help.libreoffice.org/latest/zh-CN/text/simpress/01/05170000.html"
  - title: "使用粘结点"
    url: "https://help.libreoffice.org/latest/zh-CN/text/simpress/guide/gluepoints.html"
---

# 连接符布线与端点吸附

在 Draw 选择`形状 > 插入 > 连接符`。选择直线、折线或曲线及端点标记。

1. 将指针移到源形状上显示粘结点。从一个点拖向目标形状，直到端点吸附。

2. 在指定点释放可固定连接位置。在高亮形状上释放则允许连接符选择合适的边。

![源形状 · 连接符 · 目标形状](./assets/draw-connectors.svg)

3. 拖动路径手柄移动中间线段。用`格式 > 连接符`调整线段偏移和端点间距。

4. 移动任一形状会重新布线。若某端留在原地，可将游离端重新拖至粘结点。
