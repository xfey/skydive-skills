---
name: gimp-precision-encoding
title: "位深、浮点与通道编码"
description: "分别选择存储精度与线性或感知色调间距。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["编码", "位深", "浮点", "线性光", "感知"]
sources:
  - title: "GIMP 3.0 — “Encoding” Submenu"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-encoding.html"
  - title: "GIMP 3.0 — “Mode” Submenu"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-mode.html"
---

# 位深、浮点与通道编码

GIMP 3.0 将此子菜单称为编码，2.10 对应`图像 > 精度`。设置影响整幅图像。

`图像 > 编码`

1. 使用 RGB 或灰度模式。整数通道可选 8、16 或 32 位。8 位每通道有 256 级，常用于最终交付。
2. 兼顾内存可选 **16 位浮点**，需多次运算或保留 0–1 以外的数值可选 **32 位浮点**。
3. 线性光按等光能间距编码，非线性跟随特性文件响应。提供感知（sRGB）时，该项采用 sRGB 传递曲线。

![8 位阶梯 · 浮点范围 · 色调响应](./assets/diagram.svg)

4. 平滑暗部避免用 8 位线性存储，暗部码值太少易产生色带。已有 8 位来源升位也无法恢复丢失的层次。
5. 在输出副本降低精度，对比抖动对平滑渐变的影响，保留高精度 XCF。
