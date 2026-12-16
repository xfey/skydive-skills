---
name: gimp-animation-optimize
title: "GIF 动画优化与完整帧重建"
description: "减少重复像素，恢复适合编辑的完整帧。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["优化（对 GIF）", "反优化", "回放", "动画帧", "输出自动化"]
sources:
  - title: "GIMP 3.0 — Optimize"
    url: "https://docs.gimp.org/3.0/zh_CN/plug-in-optimize.html"
  - title: "GIMP 3.0 — Playback"
    url: "https://docs.gimp.org/3.0/zh_CN/plug-in-animationplay.html"
---

# GIF 动画优化与完整帧重建

优化帧可能只包含相对上一帧的变化。单看某层可能误解实际画面。

`滤镜 > 动画 > 优化（对 GIF）`

1. 从完整帧堆叠开始，先保存 XCF。运行优化生成移除冗余像素的新图像。
2. 比较图层边界与处置后缀。小块差异层依赖上一帧继续显示。
3. 用`滤镜 > 动画 > 回放`检查各帧切换和末帧到首帧的跳转。

![完整帧 · 帧间差异 · 重建结果](./assets/diagram.svg)

4. 移动或重画优化帧之前，用`滤镜 > 动画 > 反优化`在新图像中重建完整帧。
5. 导出 GIF 动画时不要强制所有帧使用同一处置方式。内容变化大时复用有限，需比较文件大小。
