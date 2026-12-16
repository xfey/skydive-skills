---
name: gimp-despeckle-fft
title: "去除斑点与周期噪声的 FFT 处理"
description: "区分孤立异常像素和需要频域处理的周期图案。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["去除斑点", "中值", "自适应", "FFT", "周期噪声"]
sources:
  - title: "GIMP 3.0 — Despeckle"
    url: "https://docs.gimp.org/3.0/zh_CN/plug-in-despeckle.html"
  - title: "GIMP 3.0 — Search and Run a Command"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-help-search-and-run.html"
---

# 去除斑点与周期噪声的 FFT 处理

去除斑点依据邻近样本替换异常值，傅里叶变换则分离重复空间频率。

`滤镜 > 增强 > 去除斑点`

1. 在副本上选问题区域。固定邻域用中值，自适应模式可在细节附近缩小半径。
2. 半径 **1** 查看 **3×3** 像素，半径 **2** 查看 **5×5**。从能盖住斑点的最小窗口开始。
3. 设黑白电平排除不需要的极端样本。递归模式会重复操作，可能抹掉细线。

![孤立斑点 · 3 × 3 中值 · FFT 对称峰](./assets/diagram.svg)

4. 规则条纹或网纹可能在中值处理后仍存在。按 **/** 搜索 FFT 或 Fourier。原版 3.0 没有通用 FFT 编辑器。
5. 已安装兼容插件时用其正变换，成对衰减中心以外的对称峰，再执行逆变换。保留中心亮度分量。
