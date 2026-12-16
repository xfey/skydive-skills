---
name: gimp-warp-liquify
title: "扭曲变换与液化笔触"
description: "应用前用可回退的笔触推移、膨胀和平滑局部像素。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["扭曲变换", "液化", "Liquid Rescale", "移动像素", "平滑扭曲"]
sources:
  - title: "GIMP 3.0 — Warp Transform"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-warp.html"
  - title: "GIMP 3.0 — Search and Run a Command"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-help-search-and-run.html"
---

# 扭曲变换与液化笔触

扭曲变换是内置的笔刷液化工具。Liquid Rescale 是另装的接缝裁剪插件，可用性取决于版本。

`工具 > 变换工具 > 扭曲变换`，快捷键 **W**

1. 选择一个像素图层。笔刷比要改的细节略大，从低强度开始逐步推移。
2. 用移动像素模式画短笔触。增大和收缩围绕笔刷中心作用，旋涡改变角位置。
3. 按移动施加可跟随拖动控制。周期施加在指针静止时也会累积变形。

![推移 · 膨胀 · 平滑](./assets/diagram.svg)

4. 平滑扭曲可缓和突变，擦除扭曲让涂过的区域在本次操作中趋向原位。
5. 按 **Enter** 渲染，按 **Esc** 取消。只有装了兼容插件时才可按 **/** 查找 Liquid Rescale。
