---
name: kicad-derived-symbols
title: "派生符号与封装筛选规则"
description: "让多个变体共用图形与引脚，分别设置器件字段。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["符号编辑器", "派生符号", "父符号", "封装筛选规则", "符号字段"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 创建一个新符号"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#创建一个新符号"
  - title: "KiCad 9.0 · 原理图编辑器 · 符号名称与关键字"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#symbol_name_and_keywords"
  - title: "KiCad 9.0 · 原理图编辑器 · 封装筛选规则"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#footprint-filters"
---

# 派生符号与封装筛选规则

在符号编辑器选择**新建符号**，将**派生自**设为同一库中的父符号，为变体指定唯一名称。

- **继承的几何形状**包括引脚和主体图形。派生项以斜体显示。编辑父符号会改变所有变体的几何形状。

- **字段**中的值、数据手册和封装可随变体变化。仅覆盖区分变体所需的属性。

![父符号、继承关系、变体字段](./assets/controls.svg)

- **封装筛选规则**支持 `SOIC-8*` 等通配模式，限制候选项。封装字段本身存储确定的库标识。

- 若需要改变引脚编号，应**复制**父符号建立独立符号。派生符号无法单独更改引脚映射。
