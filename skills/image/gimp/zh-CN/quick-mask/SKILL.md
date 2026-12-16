---
name: gimp-quick-mask
title: "快速蒙版绘制与叠色方向"
description: "用笔刷、渐变和灰度值编辑部分选中的像素。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["切换快速蒙版", "Shift+Q", "叠色", "羽化", "选区路径"]
sources:
  - title: "GIMP 3.0 — Toggle Quick Mask"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-quick-mask-toggle.html"
  - title: "GIMP 3.0 — Using Quick Mask Mode"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-using-quickmask.html"
---

# 快速蒙版绘制与叠色方向

默认红色覆盖受保护区。叠色显示的不透明度与选中程度彼此独立。

`选择 > 切换快速蒙版`，快捷键 **Shift+Q**

1. 从已有选区开始。没有选区时默认叠色会盖住全图。
2. 按 **D** 恢复黑白色。涂白增加选中程度，涂黑减少，按 **X** 交换色块。
3. 灰色或柔边笔刷能产生半选效果。黑白渐变可生成连续过渡。

![保护区域 · 涂白 · 部分选中](./assets/diagram.svg)

4. 右击左下角快速蒙版按钮，改变叠色或它所标示的区域。继续前先确认叠色方向。
5. 再按 **Shift+Q**。蚂蚁线大致显示 50% 的边界，较弱的选中值仍有效。
