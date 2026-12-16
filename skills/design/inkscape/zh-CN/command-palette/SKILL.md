---
name: inkscape-command-palette
title: "命令面板与快捷键映射"
description: "按名称查找命令，区分菜单快捷键与画布操作修饰键。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["命令面板", "?", "快捷键", "修饰键"]
sources:
  - title: "Inkscape · 入门指南 · Customizing Keyboard Shortcuts"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/custom-keyboard-shortcuts.html"
  - title: "Inkscape · 1.4.2 源码 · command-palette.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/command-palette.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 命令面板与快捷键映射

按名称查找命令，区分菜单快捷键与画布操作修饰键。

1. 先退出文字编辑，让画布获得焦点。按 **?** 打开**视图 → 命令面板**，避免把问号输入文字。

2. 输入命令名称的一部分，用 **↑/↓** 选择结果，按 **Enter** 执行，按 **Esc** 关闭搜索。

![命令面板与快捷键映射 · 命令面板 · 搜索命令 · 执行命令](./assets/controls.svg)

3. 默认映射的主修饰键在原生 macOS 上通常为 **⌘**（Windows/Linux 为 **Ctrl**）。部分 Mac 构建或配置使用 **Control**，以菜单标注为准。

4. 在**首选项 → 界面 → 快捷键**中搜索快捷键。画布操作有单独的修饰键设置，例如按 **Control** 约束拖动。**⌥** 对应 **Alt**。
