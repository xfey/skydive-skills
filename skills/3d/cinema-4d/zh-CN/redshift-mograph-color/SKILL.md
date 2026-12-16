---
name: cinema-4d-redshift-mograph-color
title: "通过 Redshift 用户数据读取 MoGraph 颜色"
description: "通过 MoGraph 属性把每个克隆的颜色传入同一标准材质。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["RSMGColor", "Redshift", "域颜色", "颜色用户数据", "标准材质"]
sources:
  - title: "Redshift · Cinema 4D MoGraph"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Cinema+4D+MoGraph.html"
  - title: "Redshift · Color User Data"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Color+User+Data.html"
  - title: "Redshift · Color Correct"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Color+Correct.html"
  - title: "Redshift · Standard Material"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Standard_Material.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 通过 Redshift 用户数据读取 MoGraph 颜色

通过 MoGraph 属性把每个克隆的颜色传入同一标准材质。

- 为克隆加简易效果器，在**参数 → 颜色模式**选域颜色。加入线性域，在颜色重映射设置渐变。给整个克隆应用一份 Redshift 材质。

- 按 **⇧⌥F2**（Windows **Shift+Alt+F2**）打开节点编辑器。在其中按 **C** 添加 **Color User Data**。属性名预设选 **MoGraph → Color (RSMGColor)**。

![域颜色 (克隆) → 颜色用户数据 (RSMGColor) → 标准材质 (基础颜色)](./assets/controls.svg)

- 将颜色输出接到**标准材质 → 基础颜色**。中间插入 Color Correct 可调饱和度。设置醒目的默认颜色可在渲染视图定位缺少属性的对象。

- 单值权重用 **Scalar User Data → RSMGWeight**，经 Ramp 重映射后驱动粗糙度。对象显示颜色使用另一属性，所有克隆可能读取相同值。
