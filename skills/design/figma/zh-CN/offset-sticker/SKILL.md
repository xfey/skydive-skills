---
name: figma-offset-sticker
title: "矢量路径简化、删除并修复与轮廓偏移"
description: "局部或整体减少节点，让路径按固定距离外扩或内缩。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [简化路径, 偏移路径, 删除并修复, 连接方式]
sources:
  - title: "Simplify a vector path"
    url: "https://help.figma.com/hc/en-us/articles/33792593975575-Simplify-a-vector-path"
  - title: "Offset a vector path"
    url: "https://help.figma.com/hc/en-us/articles/33792861450263-Offset-a-vector-path"
---

# 矢量路径简化、删除并修复与轮廓偏移

简化改变节点数量，偏移改变轮廓位置。两者都会改写路径，可先按 **Cmd+D**（Windows **Ctrl+D**）保留原稿。

- **Simplify vector** 处理整个选区。在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜该命令，调整滑块时观察尖角和狭窄开口。

- 用 **Delete and heal** 局部删点。按 **Enter**，用 **Lasso** 只圈多余节点，按 **Shift+Delete**，相邻保留节点自动接合。

- 退出编辑模式，选 **Offset vector → Amount**。正值外扩闭合轮廓，负值内缩。

![减少节点后应用正向偏移与圆角连接](./assets/offset-sticker.svg)

- **Join** 决定圆角或方角连接。按 **Enter** 确认。两侧外扩距离 d 时，小于 **2d** 的缝隙可能闭合。

- 独立外轮廓可对下方副本执行偏移。若细节消失，按 **Cmd+Z**（Windows **Ctrl+Z**）撤销并减小 **Amount**。
