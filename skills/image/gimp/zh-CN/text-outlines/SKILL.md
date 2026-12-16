---
name: gimp-text-outlines
title: "文字轮廓与独立描边"
description: "将字形轮廓转为可复用路径，在独立图层绘制描边。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["文字转为路径", "勾画路径", "文字图层", "描边", "绘画文字"]
sources:
  - title: "GIMP 3.0 — Text to Path"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-text-to-path.html"
  - title: "GIMP 3.0 — Stroke Paths"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-path-stroke.html"
---

# 文字轮廓与独立描边

文字转为路径会记录当前字形轮廓，原文字仍可编辑。

`图层 > 文字转为路径`

1. 先选单个文字图层。此命令随图层类型出现在图层菜单。
2. 在`窗口 > 可停靠对话框 > 路径`选新轮廓。切换眼睛图标查看字腔和外缘。
3. 在文字上方新建透明层并取消选区。用`编辑 > 勾画路径`设置线宽和连接样式。

![可编辑文字 · 字形轮廓 · 勾画路径](./assets/diagram.svg)

4. 线条横跨轮廓两侧。放在不透明文字下方可遮住内半边，要得到指定外宽可将线宽设为两倍。
5. 改字后重新生成路径并勾画。判断实际边缘粗细前隐藏路径叠线。
