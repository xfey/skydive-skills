---
name: inkscape-fill-opacity
title: "填充、描边与透明通道"
description: "区分颜料透明度、对象不透明度与未设置的样式。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["填充与描边", "RGBA", "透明通道", "不透明度"]
sources:
  - title: "Inkscape · 入门指南 · The Fill and Stroke Dialog"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/fill-and-stroke-dialog.html"
  - title: "Inkscape · 1.4.2 源码 · fill-style.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/fill-style.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 填充、描边与透明通道

区分颜料透明度、对象不透明度与未设置的样式。

1. 按 **⇧⌘F**（**Ctrl+Shift+F**）打开**对象 → 填充与描边**。选**填充**调整内部，选**描边**调整轮廓颜色。

2. 选单色，按四组十六进制数编辑 **RGBA**。最后一组从 **00** 全透明到 **ff** 不透明，**80** 约为半透明。

![填充、描边与透明通道 · 填充色 · 描边色 · 对象不透明度](./assets/controls.svg)

3. 颜色的 Alpha 仅作用于该通道。对象不透明度统一影响合成后的填充、描边和箭头。单独颜色连续乘两次 50% 后为 25%。

4. 选叉号移除颜料。取消设置属性则允许继承父级样式。按 **Shift+X** 交换填充色与描边色。
