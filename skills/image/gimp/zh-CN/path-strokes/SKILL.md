---
name: gimp-path-strokes
title: "勾画路径、填充与 SVG 交换"
description: "用线条样式或绘画工具渲染路径，交换可编辑的几何轮廓。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["勾画路径", "填充路径", "SVG", "线条样式", "选区路径"]
sources:
  - title: "GIMP 3.0 — Stroke Paths"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-path-stroke.html"
  - title: "GIMP 3.0 — Fill Paths"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-path-fill.html"
  - title: "GIMP 3.0 — Paths and SVG files"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-using-paths-and-svg.html"
---

# 勾画路径、填充与 SVG 交换

路径和沿线绘制的像素相互独立。以后移动节点，已有的像素笔触会留在原处。

`编辑 > 勾画路径`

1. 先在`窗口 > 可停靠对话框 > 路径`选路径，再指定透明图层。取消限制绘画范围的选区。
2. 勾画线条时设宽度、端点、连接和虚线图案。圆角连接可避免锐角处产生长尖刺。
3. 要用笔刷勾画，先设好绘画工具和笔刷。启用模拟动态笔刷可让笔触产生变化。

![路径轮廓 · 虚线图案 · 笔刷勾画](./assets/diagram.svg)

4. 用`编辑 > 填充路径`填充封闭内部。路径到选区按钮也能将轮廓转为可用于蒙版的区域。
5. 从路径右键菜单导入或导出 SVG 路径。像素笔触、颜色和图层效果需另行保留。
