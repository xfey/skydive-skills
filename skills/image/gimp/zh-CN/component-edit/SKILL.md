---
name: gimp-component-edit
title: "颜色分量的分解、编辑与重组"
description: "单独过滤颜色模型的某个分量，再还原到原图。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["分解", "合成", "重新合成", "LAB", "HSV"]
sources:
  - title: "GIMP 3.0 — 分解"
    url: "https://docs.gimp.org/3.0/zh_CN/plug-in-decompose.html"
  - title: "GIMP 3.0 — Recompose"
    url: "https://docs.gimp.org/3.0/zh_CN/plug-in-recompose.html"
  - title: "GIMP 3.0 — 组合"
    url: "https://docs.gimp.org/3.0/zh_CN/plug-in-compose.html"
---

# 颜色分量的分解、编辑与重组

分解会生成灰度分量，重组使用它们与来源之间保存的关联。

`颜色 > 分量 > 分解`

1. 选 RGB、HSV 或 LAB，并将分量分解为图层。保持原图打开。
2. LAB 中选 L 处理明度。HSV 的明度值取最大颜色分量，与 L 的含义不同。
3. 只编辑目标分量，保留尺寸、图层顺序和其他分量以便对位。

![颜色模型 · 分量图层 · 重新组合](./assets/diagram.svg)

4. 在分解图像中用`颜色 > 分量 > 重新合成`更新原图对象。事先再制来源方便对比。
5. 要明确指定兼容的灰度来源并生成新彩色结果，可用`颜色 > 分量 > 合成`。
