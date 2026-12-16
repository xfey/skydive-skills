---
name: libreoffice-draw-cross-fading
title: "交叉淡出淡入与渐变副本"
description: "在两个形状之间插值，或按增量重复变换同一对象。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "交叉淡出淡入", "创建副本", "增量"]
sources:
  - title: "交叉淡入淡出两个对象"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/guide/cross_fading.html"
  - title: "复制对象"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/guide/duplicate_object.html"
---

# 交叉淡出淡入与渐变副本

在 Draw 选中两个绘图对象，选择`形状 > 交叉淡出淡入`生成中间形状。

1. 设定增量数。数值为 `n` 时在两个原件之间插入 `n` 个中间形状，共 `n+2` 个对象。

2. 启用属性渐变可过渡填充色与线条颜色等属性。结果为静态组合，没有播放时间轴。

![起点 · 增量 · 终点](./assets/draw-cross-fading.svg)

3. 编辑组合或取消组合可修改单步形状。增量数越大，相邻形状差异越小。

4. 只有一个起始形状时用`编辑 > 创建副本`（`Shift+F3`）。可设置份数、偏移、旋转、尺寸变化和结束颜色。
