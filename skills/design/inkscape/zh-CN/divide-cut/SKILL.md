---
name: inkscape-divide-cut
title: "分割与剪切路径"
description: "使用上层切割线生成填充块或开放轮廓段。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["分割", "剪切路径", "交点", "开放路径"]
sources:
  - title: "Inkscape · 入门指南 · Boolean Operations"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/boolean-operations.html"
  - title: "Inkscape · 1.4.2 源码 · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 分割与剪切路径

使用上层切割线生成填充块或开放轮廓段。

1. 将切割路径放在目标上方并选中两者。要彻底切开，让切割线伸出两侧。切口沿切割路径的中心线形成。

2. 用**路径 → 分割**（**⌘/**，**Ctrl+/**）把下层区域分成闭合块。切割路径被消耗，各块保留下层样式。

![分割与剪切路径 · 上层切割线 · 闭合块 · 开放轮廓](./assets/controls.svg)

3. 用**路径 → 剪切路径**（**⌥⌘/**，**Ctrl+Alt+/**）在交点断开下层轮廓。填充消失，断口之间不会添加新边。

4. 剪切前给下层路径可见描边。若需要指定宽度的缝隙，可将上层描边转路径，再用**差集**。
