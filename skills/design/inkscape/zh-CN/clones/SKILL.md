---
name: inkscape-clones
title: "关联克隆与断开克隆"
description: "共用源对象几何并分别变换各个实例。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["创建克隆", "选择原始对象", "断开克隆", "继承"]
sources:
  - title: "Inkscape · 入门指南 · Cloning Objects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/cloning-objects.html"
  - title: "Inkscape · 1.4.2 源码 · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 关联克隆与断开克隆

共用源对象几何并分别变换各个实例。

1. 执行**编辑 → 克隆 → 创建克隆**（**⌥D**，**Alt+D**）。移开选中的克隆，各实例可以独立缩放与旋转。

2. 选中克隆按 **Shift+D** 定位原始对象。编辑原节点会更新关联实例。对普通路径按 **⌘D**（**Ctrl+D**）创建的副本相互独立。

![关联克隆与断开克隆 · 原始对象 · 克隆 · 断开克隆](./assets/controls.svg)

3. 要分别设色，可取消源对象的填充或描边设置，让克隆通过继承提供颜色。原对象明确指定的颜色优先。

4. 用**断开克隆**（**⇧⌥D**，**Shift+Alt+D**）把实例变成可编辑几何。嵌套引用可用**递归断开克隆**。
