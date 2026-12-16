---
name: inkscape-undo-history
title: "撤销历史与连续编辑"
description: "浏览文档的编辑序列并查看重复操作。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["撤销历史", "撤销", "重做", "连续操作"]
sources:
  - title: "Inkscape · 入门指南 · Managing the Workspace"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/managing-workspace.html"
  - title: "Inkscape · 1.4.2 源码 · undo-history.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/undo-history.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 撤销历史与连续编辑

浏览文档的编辑序列并查看重复操作。

1. 用 **⇧⌘H**（**Ctrl+Shift+H**）打开**编辑 → 撤销历史**。高亮行标识当前文档状态。

2. 选取先前一行可依次撤销后续操作。展开折叠行可查看其中记录的各次更改。

![撤销历史与连续编辑 · 折叠操作 · 撤销 · 重做](./assets/controls.svg)

3. 单击后面的行可重做到该位置。单步撤销和重做使用 **⌘Z**（**Ctrl+Z**）与 **⇧⌘Z**（**Ctrl+Shift+Z**）。

4. 从先前状态开始新编辑会丢弃待重做序列。若关闭文档后还要保留两种结果，可分别保存副本。
