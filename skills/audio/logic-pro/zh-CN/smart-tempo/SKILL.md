---
name: logic-pro-smart-tempo
title: "智能速度的项目模式与片段跟随"
description: "选择保留、调整或自动模式，并控制每段录音跟随项目网格的程度。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["智能速度", "保留", "调整", "自动", "Flex 与跟随"]
sources:
  - title: "Apple · Logic Pro · 选取项目速度模式"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpca199cf6/mac"
  - title: "Apple · Logic Pro · 选取智能速度设置"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb7abb9cc/mac"
  - title: "Apple · Logic Pro · Logic Pro 12 新功能"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp022a8b80/mac"
---

# 智能速度的项目模式与片段跟随

LCD 决定项目网格能否变化，片段检查器决定音频是否随网格伸缩。

1. 点按 LCD 速度栏中部。“保留项目速度”在录音和导入时保留已有速度事件。

2. “调整项目速度”按输入的演奏生成速度变化。按 **G** 展开全局轨道，在速度轨道查看结果。

3. “自动模式”在已有音乐速度参考的区段保留速度。空项目首次录音时，开节拍器即保留，关闭则调整。

![哪一方跟随速度](./assets/diagram.svg)

4. 选中音频按 **I**。在 12.3 及以后版本的片段检查器中勾选 Flex 并设定“智能速度”，较早版本用“Flex 与跟随”。关时忽略文件速度，开时据此伸缩。

5. “开 + 匹配小节”对齐强拍，“开 + 匹配小节和节拍”还会对齐小节内各拍。文件强拍识别有误时先校正强拍。
