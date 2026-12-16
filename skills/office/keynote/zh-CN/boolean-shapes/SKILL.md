---
name: keynote-boolean-shapes
title: "形状布尔运算的混合、交叉、减少与排除"
description: "根据重叠区域及堆叠顺序合并形状、取交集或切割轮廓。"
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["混合", "交叉", "减少", "排除", "合并", "交集", "减去"]
sources:
  - title: "在 Mac 上的 Keynote 讲演中合并或拆分形状 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tane80cfd59d/16.0/mac/1.0"
  - title: "Mac 上 Keynote 讲演的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tanfde4a3e6d/16.0/mac/1.0"
---

# 形状布尔运算的混合、交叉、减少与排除

根据重叠区域及堆叠顺序合并形状、取交集或切割轮廓。

1. 按住 ⇧ 点按两个相接或重叠的形状。打开`格式 > 排列`，使用底部按钮。若要保留独立路径，可先按 ⌘D 复制。

2. **混合**将两块填充区域合并为一个形状，消除内部边界。

3. **交叉**仅保留重叠区域，可用一个形状的轮廓裁切另一个。

![混合（合并全部），交叉（取交集），减少（减去上层），排除（去掉重叠区）](./assets/diagram.svg)

4. **减少**从后方形状减去前方形状。先选切割形状按 ⇧⌘F 置顶，再同时选择两者。单改选择顺序无法反转结果。

5. **排除**挖掉重叠区域并保留两侧。一个形状完全位于另一个内部时，结果中间镂空。
