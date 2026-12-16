---
name: final-cut-pro-magnetic-mask
title: "磁性蒙版参考帧与边缘修正"
description: "通过正负取样分离运动区域，再修正漂移。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["磁性蒙版", "参考帧", "转描"]
sources:
  - title: "Apple · 添加磁性蒙版"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver1d67e3a53/mac"
  - title: "Apple · 编辑磁性蒙版"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver43e886e74/mac"
  - title: "Apple · 将磁性蒙版添加到视频效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verb8cd56d13/mac"
  - title: "Larry Jordan · Create Multiple Magnetic Masks in Apple Final Cut Pro 11"
    url: "https://larryjordan.com/articles/create-multiple-magnetic-masks-in-apple-final-cut-pro-11/"
---

# 磁性蒙版参考帧与边缘修正

独立磁性蒙版改变透明度。附在效果上的蒙版限制该效果的作用区域。

1. 停在轮廓清楚的一帧。用“修改 > 添加磁性蒙版”（**⌃⌘M**）抠出主体，或从效果的蒙版菜单添加磁性蒙版。

2. 用“添加”滴管点按内部，用“移除”排除误选区域。按住 **⌥** 暂时切换工具。在检视器按住 **⇧** 拖移可调整笔刷大小。

![添加、移除与漂移修正，添加、移除、参考帧](./assets/diagram.svg)

3. 点按“分析”处理整个片段，也可向前或向后分析。在首次漂移帧补点或涂刷修正，再朝误差延续方向分析。

4. 按 **⌃⌥⌘M** 打开磁性蒙版编辑器。黄点表示参考帧，白点表示笔刷编辑。用箭头返回取样帧。

5. 点按“完成”。存在多个区域时，分别查看各蒙版，再决定是否反转合并结果。
