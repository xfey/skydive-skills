---
name: logic-pro-selection-processing
title: "基于所选部分的处理与新分段"
description: "用两套插件链对框选范围渲染效果，并保留未处理的分段。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["基于所选部分的处理", "选取框", "音频效果"]
sources:
  - title: "Apple · Logic Pro · 使用基于所选部分的处理"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp58245be1/mac"
  - title: "Apple · Logic Pro · 选择片段的某些部分"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpf7c0ae21/mac"
---

# 基于所选部分的处理与新分段

基于所选部分的处理会把效果渲染到选定范围的音频中，与轨道上的实时插入效果分开。

1. 用选取框工具拖过音频，或选择整个片段。按 **⌥⇧P** 打开“基于所选部分的处理”。

2. 在 A 链从上到下添加效果。在 B 链设置另一组插件，切换 A、B 选择要应用的处理链。

3. 按 **⌥⇧空格键** 试听选区。在“增益”中选“不更改”保留处理后的电平，或选“响度补偿”匹配感知响度。

![备选处理链](./assets/diagram.svg)

4. 启用“在选取框边界处拆分”可将选区独立成片段。“创建新分段”将处理结果与原音频一起保存在分段文件夹中。

5. 延迟或混响超过终点时包括音频尾音。点按“应用”，在其他选区按 **⌃⌥P** 可再次应用上次处理。
