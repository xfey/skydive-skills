---
name: logic-pro-stem-bounces
title: "子组大分轨与共用效果返回"
description: "分次并轨子组处理和共用空间效果，保持文件对齐并保留侧链触发。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["大分轨", "辅助通道", "总线", "独奏", "并轨"]
sources:
  - title: "Apple · Logic Pro · 创建混音子组"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp8e8310ed/mac"
  - title: "Apple · Logic Pro · 将项目并轨到音频文件"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp785a41c3/mac"
  - title: "Apple · Logic Pro · 为信号流通道条创建轨道"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp15757aa8/mac"
  - title: "Why Logic Pro Rules · Exporting send effects"
    url: "https://whylogicprorules.com/export-send-auxiliary-effects/"
---

# 子组大分轨与共用效果返回

要让大分轨重新相加还原混音，每条可听通路只应出现一次。干声子组和共用效果分别计算。

1. 在混音器（**X**）将每组输出送到各自的总线和辅助通道。共用混响使用独立的发送返回。所有辅助通道连接同一立体声输出。

2. 设置包含衰减的共同循环。按 **⌘B**，各次使用相同起止点、格式与采样速率。关闭正常化和自动延长尾音以保持等长。

3. 逐组并轨时静音其他子组返回和共用混响返回。让返回之前提供侧链的源通道保持工作，使压缩器仍收到触发信号。

![相同范围内分次并轨](./assets/diagram.svg)

4. 并轨湿声时保留全部混响发送。在发送之后静音干声子组输出，只并轨全湿返回。

5. 若各大分轨要在母带处理前相加，旁通立体声总线的非线性处理。限制器对独立子组的反应不同。另行并轨处理后的立体声混音。
