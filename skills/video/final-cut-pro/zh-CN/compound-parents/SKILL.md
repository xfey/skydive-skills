---
name: final-cut-pro-compound-parents
title: "复合片段的父项、实例与拆分"
description: "控制嵌套编辑的作用范围，隔离单个实例。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["复合片段", "父片段", "打开片段"]
sources:
  - title: "Apple · 创建复合片段"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verca9e8d33/mac"
  - title: "Apple · 编辑复合片段"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verca9e8672/mac"
  - title: "Apple · 复合片段介绍"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verbbd3496b/mac"
---

# 复合片段的父项、实例与拆分

内部修改会传递给同一父片段的子片段。添加到外层时间线片段的效果仅属于当前实例。

1. 选中时间线中的多个层并按 **⌥G**，为复合片段命名，选择存放父片段的事件。

2. 连按复合片段打开内部序列并进行编辑。按 **⌘[** 返回，按 **⌘]** 再次进入。

![编辑复合片段内部，实例 A、实例 B、独立实例 C、父片段 1、父片段 2](./assets/diagram.svg)

3. 若新增内容超出外层边界，在上层时间线中延长该实例的结尾以显示新增帧。

4. 要单独修改内容，先选择一个实例，选取“片段 > 引用新的父片段”，再打开该实例编辑新父项。

5. 按 **⇧⌘G** 把所选实例拆为组成片段。施加在外层容器上的整体效果会随容器一起移除。
