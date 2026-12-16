---
name: rhino-command-aliases
title: "指令行、别名与跨语言巨集"
description: "用别名调用一串英文指令和选项，让巨集跨语言运行。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["别名", "指令巨集", "指令行", "Zoom"]
sources:
  - title: "McNeel · Rhino 8 · 别名选项"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/options/aliases.htm"
  - title: "McNeel · Rhino 8 · Rhino 脚本"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/information/rhinoscripting.htm"
  - title: "McNeel · Rhino 8 · Rhino 视窗"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/user_interface/rhino_window.htm"
  - title: "McNeel · Rhino 8 · Zoom"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/zoom.htm"
  - title: "McNeel · Rhino 8 · Grasshopper"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/grasshopper.htm"
---

# 指令行、别名与跨语言巨集

巨集中的空格通常相当于按一次 Enter。按指令行的提示顺序组合各步。

- 在工作视窗输入指令并从自动完成列表选择。点选指令行选项或键入名称，按 Enter 接受当前值，Esc 取消。

- 在 Mac 的 Rhino 设置中打开**别名**（Windows 用**工具 → 选项 → 别名**）。新增别名如 `zpick`，填写**指令巨集**。

![指令行、别名与跨语言巨集 · 别名 / 指令 / 选项](./assets/controls.svg)

- `! _Zoom _Selected` 先取消当前指令，再缩放至选取的物件。英文指令和选项**分别**加 `_` 才能在其他语言环境执行。

- 连字符可让支持脚本的指令显示指令行选项。例如先输入 Grasshopper 脚本指令 `_-Grasshopper` 查看可用选项，再写入参数。
