---
name: logic-pro-quick-swipe-comping
title: "分段文件夹与快速扫动合成"
description: "扫选重叠分段来组装合成，调整接缝并选择展平或合并。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["分段文件夹", "片段文件夹", "快速扫动合成", "展平"]
sources:
  - title: "Apple · Logic Pro · 创建并保存合成"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb193382e/mac"
  - title: "Apple · Logic Pro · 编辑合成"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb19217b1/mac"
  - title: "Apple · Logic Pro · 展平和合并分段文件夹"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb1998a98/mac"
---

# 分段文件夹与快速扫动合成

分段文件夹在每个时段只播放一段所选录音。顶部一行显示合成结果。

1. 在 `Logic Pro > 设置 > 录音 > 重叠轨道录音 > 音频循环打开` 选“创建分段文件夹”。按 **C** 开启循环，再按 **R** 录多遍。

2. 展开音频分段文件夹，开启左上角的快速扫动合成。用指针扫过一个分段的局部，仅替换合成中的相应时段。

3. 拖移所选部分边缘调整接缝。点按另一行中未选的对应区段，即可在相同范围换用另一分段。

![扫选范围与合成结果](./assets/diagram.svg)

4. 从文件夹菜单选“复制合成”保留一个版本。要剪切和移动分段片段本身，先关闭快速扫动合成。

5. “展平”以选中的片段和交叉渐变替代文件夹。“展平并合并”则渲染为一个新音频文件。两者都会移除该文件夹的备选行。
