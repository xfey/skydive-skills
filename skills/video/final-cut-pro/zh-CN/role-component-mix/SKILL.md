---
name: final-cut-pro-role-component-mix
title: "处理复合片段中的角色混音"
description: "对相同角色的多个片段统一施加音频处理。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["角色组件", "复合片段", "分组混音"]
sources:
  - title: "Apple · 在复合片段中使用音频角色"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver2adbd7173/mac"
  - title: "Apple · 在音频通道条中显示音频组件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver7b5986f35/mac"
  - title: "Apple · 添加音频效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verb71ca88f/mac"
---

# 处理复合片段中的角色混音

复合片段可将内部片段按角色分配汇总为角色组件。

1. 先为各输入分配子角色。选择序列，按 **⌥G** 创建复合片段。

2. 选中外层片段，打开“音频检查器 > 音频配置 > 将组件显示为”。选角色可合并对白，选子角色可分开麦克风。

![统一处理对白，对白 1、对白 2、对白汇总、压缩器](./assets/diagram.svg)

3. 按 **⌃⌥S** 展开组件。选中目标波形，从 **⌘5** 效果浏览器把音频效果直接拖到该组件上。

4. 调整组件音量可统一改变该组电平。要在汇总前修正单独输入，连按复合片段后编辑内部源片段。
