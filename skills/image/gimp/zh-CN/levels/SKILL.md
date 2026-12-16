---
name: gimp-levels
title: "色阶的输入、伽马与输出限制"
description: "重映射黑白点，区分输入剪切和输出压缩。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["色阶", "输入色阶", "输出色阶", "伽马", "直方图"]
sources:
  - title: "GIMP 3.0 — Levels"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-levels.html"
  - title: "GIMP 3.0 — Histogram Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-histogram-dialog.html"
---

# 色阶的输入、伽马与输出限制

输入端点指定哪些数值变成黑白，输出端点限定结果能有多暗或多亮。

`颜色 > 色阶`

1. 整体调整用明度，校色偏可选单个 RGB 通道。移动端点前先读直方图。
2. 在 8 位标尺下，默认输出范围内输入 **12–240** 会把不高于 12 的值变黑，不低于 240 的值变白。
3. 中间滑块左移提亮中间调，右移压暗。伽马 **1.00** 保持归一化后的线性斜坡。

![直方图 · 输入范围 · 中间调伽马](./assets/diagram.svg)

4. 将输出设为 **8–247** 可抬黑压白。输入端已剪掉的细节无法由此恢复。
5. 灰滴管只点已知中性区域。对比 RGB 各通道，关闭合并滤镜以便后调。
