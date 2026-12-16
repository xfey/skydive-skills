---
name: logic-pro-send-modes
title: "混音器发送位置与独立声像"
description: "在推子前后取出信号，用推子控制发送并制作独立监听混音。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["发送", "推子前", "推子后", "声像后"]
sources:
  - title: "Apple · Logic Pro · 通过发送效果发送音频"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp8ea0091c/mac"
  - title: "Apple · Logic Pro · 单独调整发送的声像"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp434ffa19/mac"
---

# 混音器发送位置与独立声像

发送把通道信号分给总线。发送位置决定音量和声像变化是否传到目的位置。

1. 按 **X**，在通道条选 `发送 > 总线`。选空闲总线生成辅助通道，调高发送旋钮。再次打开发送菜单选择取信号的位置。

2. “推子前”在音量和声像之前取信号，蓝色旋钮在插槽左侧。用于不跟随主混音推子变化的耳机混音。

3. “推子后”跟随通道推子，在声像之前取信号。“声像后”同时跟随两者，旋钮带绿色圆环。

![三种发送位置](./assets/diagram.svg)

4. 在发送菜单选“独立声像”可单独定位发送。用“将声像拷贝到发送”从通道当前声像开始设置。

5. 对监听总线启用“推子控制发送”。混音器推子现在调整发往该总线的电平。退出此模式后恢复控制主电平。
