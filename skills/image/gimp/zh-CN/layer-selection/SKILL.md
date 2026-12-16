---
name: gimp-layer-selection
title: "多图层选择、移动与锁定"
description: "同时移动不相邻的图层，分别保护位置、像素或透明度。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["图层", "多选", "图层集合", "锁定", "移动"]
sources:
  - title: "GIMP 3.0 — Image Structure Related Dialogs"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-dialogs-structure.html"
  - title: "GIMP 3.0 — 移动"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-move.html"
  - title: "GIMP - GIMP 3.0 Release Notes"
    url: "https://www.gimp.org/release-notes/gimp-3.0.html"
---

# 多图层选择、移动与锁定

GIMP 3.0 通过选中多行执行联合操作。2.10 用链条图标链接图层进行变换。

`窗口 > 可停靠对话框 > 图层`，快捷键 **Cmd+L**（Windows/Linux 为 **Ctrl+L**）

1. 单击一行，再按 **Shift** 点另一行选中连续范围。按 **Cmd**（Windows/Linux 为 **Ctrl**）单击可逐行切换。
2. 查看列表上方的选中数量。点搜索图标输入部分名称选中匹配图层。
3. 用搜索框下方的加号保存命名集合，以后从同一弹窗调用。

![图层列表 · 选中多行 · 同步位移](./assets/diagram.svg)

4. 按 **M**，选图层目标和**移动选中图层**。按指针位置拾取可能会改变目标。
5. 点锁定栏可分别保护位置和大小、像素或透明通道。使用只接受单个目标的滤镜前选回一层。
