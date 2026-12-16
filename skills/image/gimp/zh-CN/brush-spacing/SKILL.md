---
name: gimp-brush-spacing
title: "笔刷尖端、间距与自定义印章"
description: "控制笔刷印迹间隔，保存可重复使用的笔尖。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["笔刷", "笔刷尖端", "25% 间距", "连续笔触", "绘画文字"]
sources:
  - title: "GIMP 3.0 — Brushes Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-brush-dialog.html"
  - title: "GIMP 3.0 — 画笔"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-paintbrush.html"
  - title: "GIMP 3.0 — Creating a brush quickly"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-creating-brush-quickly.html"
---

# 笔刷尖端、间距与自定义印章

笔触由连续印迹组成，间距按笔刷尺寸的比例计算。

`窗口 > 可停靠对话框 > 笔刷`

1. 新建生成式笔刷或再制可编辑笔刷。在笔刷编辑器设半径、硬度、宽高比和角度。
2. 选画笔（**P**），在工具选项设工作直径，覆盖当前工具的笔刷大小。
3. 直径 40 px、间距 **25%** 时印迹中心约相隔 10 px。调小连接更平滑，超过 100% 可分开印章。

![笔刷尖端 · 25% 间距 · 连续笔触](./assets/diagram.svg)

4. 自定义取样笔尖时选中并复制像素，先用剪贴板笔刷试画。
5. 用`编辑 > 粘贴为 > 粘贴为新笔刷`命名并设间距。灰度蒙版使用前景色，彩色笔刷保留自身颜色。
