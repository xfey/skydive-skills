---
name: pages-boolean-shapes
title: "形状的混合、交叉、减少与排除"
description: "按重叠区域预判保留的轮廓，拆分复合形状。"
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["混合", "交叉", "减少", "排除"]
sources:
  - title: "在 Mac 上的 Pages 文稿中合并或拆分形状 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tan719325126/15.4/mac/1.0"
  - title: "Mac 上 Pages 文稿的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tanc0ffef022/15.1/mac/1.0"
---

# 形状的混合、交叉、减少与排除

按重叠区域预判保留的轮廓，拆分复合形状。

1. 按住 ⇧ 点按同页上相接或重叠的形状，打开`格式 > 排列`，使用底部按钮。若需保留独立路径，先按 ⌘D 制作副本。

2. “混合”将填充区域合成一个形状。“交叉”只保留共有区域，因此仅边缘接触时没有可保留的重叠面积。

3. “减少”从后层形状中切去前层。先选切割形状按 ⇧⌘F 置于最前，再同时选中两者。调换选择次序不会改变层级。

![混合（合并两者），交叉（仅保留重叠），减少（后层减前层），排除（保留非重叠区）](./assets/diagram.svg)

4. “排除”去掉重叠部分，保留两侧的非重叠区域。一个形状完全位于另一个内部时会形成镂空。

5. 对复合图形或支持的 SVG 使用`格式 > 形状和线条 > 拆分`。若各部分仍一起选中，先取消成组。已经合成的单一轮廓可能没有可拆分的部分。
