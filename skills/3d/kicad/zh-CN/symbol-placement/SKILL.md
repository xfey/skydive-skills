---
name: kicad-symbol-placement
title: "符号放置、单元选择与引脚对齐"
description: "选择库符号，让引脚连接点落在原理图栅格上。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "放置符号", "单元", "引脚栅格", "A"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 放置符号"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#placing-symbols"
  - title: "KiCad 9.0 · 原理图编辑器 · 编辑符号属性"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#editing-symbol-properties"
  - title: "KiCad 9.0 · 原理图编辑器 · 网格和捕获"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#snapping"
---

# 符号放置、单元选择与引脚对齐

在原理图编辑器按 **A** 使用**放置 → 放置符号**。按名称或关键字筛选，展开多单元符号选择单元。

- 在**预览**中核对引脚排列与封装。封装筛选只能缩小范围，仍需核对引脚与焊盘的对应关系。

- 按 **R** 旋转悬浮符号，**X**、**Y** 镜像。单击定位，按 **Esc** 退出放置。

![单元 A、旋转 90°、引脚对齐栅格](./assets/controls.svg)

- 常用连接栅格为 **50 mil**。将引脚外端捕捉到连线端点，符号轮廓与连线相交不会形成结点。

- 按 **E** 打开属性，**U**、**V**、**F** 分别编辑位号、值和封装。按 **G** 移位可带动已接连线。
