---
name: gimp-convolution
title: "卷积矩阵的系数与边缘检测"
description: "设计局部锐化或平均卷积核，明确边界处理。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["卷积矩阵", "索贝尔", "边缘检测", "卷积核", "滤镜"]
sources:
  - title: "GIMP 3.0 — Convolution Matrix"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-convolution-matrix.html"
  - title: "GIMP 3.0 — Sobel"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-filter-edge-sobel.html"
---

# 卷积矩阵的系数与边缘检测

每个输出样本先将邻近值加权求和，再除以除数并加上偏移。

`滤镜 > 常规 > 卷积矩阵`

1. 中央设 **1**，其余为零，除数 **1**，偏移 **0**，结果还原输入。
2. 方框平均可把中央 3×3 全部设为 1，除数设 **9**。相除后权重总和为一。
3. 锐化可把中央设 **5**，上下左右设 **−1**，除数为 **1**。其余保持零。

![3 × 3 卷积核 · 阶跃边缘 · 边缘响应](./assets/diagram.svg)

4. 手动指定除数时关闭自动归一化。比较边界处理，需要保持透明度时排除透明通道。
5. 系数和为零的核可突出变化。现成方向边缘检测可用`滤镜 > 边缘检测 > 索贝尔`。
