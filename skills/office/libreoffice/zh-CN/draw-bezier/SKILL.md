---
name: libreoffice-draw-bezier
title: "贝塞尔节点与切线手柄"
description: "将基本形状转换为曲线，逐段调整路径。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "贝塞尔曲线", "编辑点", "手柄"]
sources:
  - title: "编辑曲线"
    url: "https://help.libreoffice.org/latest/zh-CN/text/simpress/guide/line_edit.html"
  - title: "编辑接点"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/05270000.html"
  - title: "转换成曲线"
    url: "https://help.libreoffice.org/latest/zh-CN/text/simpress/01/13050100.html"
---

# 贝塞尔节点与切线手柄

选中形状，执行`形状 > 转换 > 变成曲线`。转换后原来的参数控件会变为可编辑节点。

1. 按 `F8` 编辑节点。拖动方形节点移动线段端点，拖动圆形手柄改变曲率。

2. 角点的两侧切线方向可独立改变，平滑点的手柄保持共线，对称点还会保持长度相等。

![角点 · 平滑点 · 对称点](./assets/draw-bezier.svg)

3. 用节点工具栏在线段上插点，或把直线段改成曲线。删除节点会重新连接相邻节点。

4. 闭合路径会连接首尾节点。整体调整形状大小前先退出节点编辑。
