---
name: logic-pro-region-fades
title: "渐变曲线、交叉渐变与加减速"
description: "使用渐变工具塑造片段过渡，将电平渐变改为磁带式速度变化。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["渐变工具", "加速", "减速", "交叉渐变"]
sources:
  - title: "Apple · Logic Pro · 在音频片段上创建渐变"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpf7c0ee6c/mac"
  - title: "Apple · Logic Pro · 编辑渐变"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpf7c0cd53/mac"
---

# 渐变曲线、交叉渐变与加减速

音频片段边缘可以渐变电平或改变播放速度，两者共用时长栏。

1. 按 **T** 在轨道区域工具菜单中选择渐变工具。横跨片段开头或结尾拖移，水平距离决定渐变时长。

2. 拖移曲线本身改变弯曲程度。在 `片段检查器 > 更多` 中输入渐入、渐出和曲线数值进行精调。

3. 跨相邻音频片段接缝拖移建立交叉渐变。在检查器选 `X` 交叉渐变，或选 `EqP` 等功率，减少不相关素材在中点的电平下降。

![过渡曲线](./assets/diagram.svg)

4. 将“渐入”切换为“加速”，开头速度和音高一起上升。将“渐出”切换为“减速”，结尾降调并停下。

5. 拉长速度渐变会让变化占用更多音频。按住 Control 点按渐变区域，选“移除渐变”可清除。
