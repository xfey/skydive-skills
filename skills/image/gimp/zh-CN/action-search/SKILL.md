---
name: gimp-action-search
title: "搜索操作与设置键盘快捷键"
description: "查找隐藏的 GEGL 操作，为常用命令分配快捷键。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["搜索并运行一个命令", "搜索操作", "GEGL", "键盘快捷键", "工作区"]
sources:
  - title: "GIMP 3.0 — Search and Run a Command"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-help-search-and-run.html"
  - title: "GIMP 3.0 — Keyboard Shortcuts"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-edit-keyboard-shortcuts.html"
  - title: "GIMP - GIMP 3.0 Release Notes"
    url: "https://www.gimp.org/release-notes/gimp-3.0.html"
---

# 搜索操作与设置键盘快捷键

搜索在当前图像环境中执行命令，编辑快捷键则会改变以后的按键行为。

`帮助 > 搜索并运行一个命令`，快捷键 **/**

1. 先让画布获得焦点，否则斜杠会输入到文本框。
2. 输入部分命令名。3.0 的结果包含菜单位置和已安装的 GEGL 操作。
3. 选中匹配项按 **Enter**。命令变灰时需先切到兼容的目标，例如仅选一个像素图层。

![关键词 · 菜单路径 · 按键绑定](./assets/diagram.svg)

4. 打开 `GIMP > 键盘快捷键`（Windows/Linux 为`编辑 > 键盘快捷键`），按名称筛选，点快捷键栏并按下新组合键，查看有无冲突。
5. 选中快捷键后按 **Backspace** 清除绑定。尽量给工具切换留出单字母键。
