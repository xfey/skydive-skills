---
name: gimp-psd-handoff
title: "PSD 图层交接与剪切路径"
description: "准备分层交换副本，选择需在导出前渲染的特性。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["PSD", "命名图层", "剪切路径", "合成外观", "输出自动化"]
sources:
  - title: "GIMP 3.0 — Export As…"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-file-export-as.html"
  - title: "GIMP - GIMP 3.0 Release Notes"
    url: "https://www.gimp.org/release-notes/gimp-3.0.html"
  - title: "gimp/plug-ins/file-psd/psd-export.c at GIMP_3_0_0 · GNOME/gimp · GitHub"
    url: "https://github.com/GNOME/gimp/blob/GIMP_3_0_0/plug-ins/file-psd/psd-export.c"
---

# PSD 图层交接与剪切路径

PSD 和 XCF 的编辑模型不同。合成外观一致时，可编辑数据仍可能不同。

`文件 > 导出为`，快捷键 **Cmd+Shift+E**（Windows/Linux 为 **Ctrl+Shift+E**）

1. 先保存 XCF。再制图像，在副本整理图层后输入 **.psd** 目标。
2. 保留简单的命名图层和蒙版。依赖 GIMP 混合的复杂组或不兼容 GEGL 效果可在副本上渲染。
3. 剪切路径需先在路径中准备封闭轮廓。启用指定剪切路径，按名称选择。

![命名图层 · 剪切路径 · 合成外观](./assets/diagram.svg)

4. 交付 CMYK 时先选约定的软打样特性文件，再核对 PSD 颜色与元数据选项。
5. 重开副本，对照平整参考图检查蒙版、文字、混合结果和透明度。保留 XCF 以继续修改文字和效果。
