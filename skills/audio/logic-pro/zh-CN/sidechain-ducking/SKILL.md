---
name: logic-pro-sidechain-ducking
title: "用触发总线进行压缩器侧链闪避"
description: "把外部触发信号送至检测器，独立调整被压低信号的衰减与恢复时间。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["侧链", "闪避", "压缩器", "总线"]
sources:
  - title: "Apple · Logic Pro · 压缩器侧链参数"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgce0b2501de/mac"
  - title: "Apple · Logic Pro · 通过发送效果发送音频"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp8ea0091c/mac"
  - title: "Why Logic Pro Rules · External and internal sidechaining"
    url: "https://whylogicprorules.com/external-vs-internal-sidechaining/"
---

# 用触发总线进行压缩器侧链闪避

压缩器插在需要压低的通道，侧链提供触发衰减的时机与电平。

1. 在目标通道插入 `音频效果 > 动态 > 压缩器`。单一触发源可在插件窗口顶部“侧链”菜单中直接选轨道。

2. 多个触发源可发送到同一空闲总线，侧链选择该总线。将新辅助返回设为“无输出”，避免触发声重复混入。

3. 用推子前发送让触发电平独立于源推子。打开压缩器的侧链面板，启用 `Listen` 调整检测滤波器，然后关闭试听。

![音频通路与检测输入](./assets/diagram.svg)

4. 降低阈值直到触发产生增益衰减。增大比率可加强闪避，缩短起音时间可更早压低目标。

5. 用释音时间控制恢复间隔。120 BPM 时八分音符为 250 毫秒，可用作两次触发间的恢复时间参考。
