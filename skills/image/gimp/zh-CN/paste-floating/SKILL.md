---
name: gimp-paste-floating
title: "原位粘贴与浮动数据"
description: "保留复制坐标、合并剪贴板图层或把像素固定到蒙版。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["粘贴", "粘贴至原位", "浮动选区", "固定", "图层合成"]
sources:
  - title: "GIMP 3.0 — Paste"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-edit-paste.html"
  - title: "GIMP 3.0 — Paste as"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-edit-paste-as.html"
  - title: "GIMP - GIMP 3.0 Release Notes"
    url: "https://www.gimp.org/release-notes/gimp-3.0.html"
---

# 原位粘贴与浮动数据

3.0 普通粘贴会新建图层内容。2.10 通常先产生浮动选区。

`编辑 > 粘贴`，快捷键 **Cmd+V**（Windows/Linux 为 **Ctrl+V**）

1. 先用`编辑 > 复制可见`取得可见合成。普通复制取选中的内容。
2. 用`编辑 > 粘贴至原位`保留来源坐标。普通粘贴的位置受目标视图和选区影响。
3. 要把复制的多层合为一层，选`编辑 > 粘贴为 > 粘贴为单图层`。

![剪贴板 · 新图层 · 固定](./assets/diagram.svg)

4. 向现有蒙版插入灰度内容时，先点蒙版缩略图，再选`编辑 > 粘贴为 > 粘贴为浮动数据`。
5. 定位后用`图层 > 固定浮动图层或蒙版`并入目标。要独立移动则将浮动数据转成新图层。
