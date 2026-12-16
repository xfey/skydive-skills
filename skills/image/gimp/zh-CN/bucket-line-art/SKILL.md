---
name: gimp-bucket-line-art
title: "油漆桶填充的线条检测与闭合"
description: "以独立线稿层为边界，向另一图层填色。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["油漆桶填充", "边界", "闭合缺口", "线下填色", "绘画文字"]
sources:
  - title: "GIMP 3.0 — 油漆桶填充"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-bucket-fill.html"
  - title: "GIMP 3.0 — Patterns Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-pattern-dialog.html"
---

# 油漆桶填充的线条检测与闭合

线条检测从另一绘制对象取得边界，并能跨过小缺口。

`工具 > 绘画工具 > 油漆桶填充`，快捷键 **Shift+B**

1. 在线条下新建透明填充层，选前景色、背景色或图案作为填充材料。
2. 选线条艺术检测填充区域模式。轮廓在上方一层时将来源指向该层。
3. 透明底线稿可按不透明度检测，浅色实底上的深色线可按灰度检测。

![边界 · 闭合缺口 · 线下填色](./assets/diagram.svg)

4. 开启自动闭合，把最大间隙长度调到略大于断口宽度。太大会封住原本要留的开口。
5. 点击区域内部。调节向线下扩展的范围消除白边，隐藏线稿层检查。
