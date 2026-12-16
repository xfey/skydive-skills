---
name: logic-pro-low-latency-monitoring
title: "低延迟监听模式与缓冲区大小"
description: "控制音频接口缓冲，辨认录音时被旁通的插件与发送。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["低延迟监听模式", "I/O 缓冲区大小", "低延迟安全"]
sources:
  - title: "Apple · Logic Pro · 处理插件延迟"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpe11997ba/mac"
  - title: "Apple · Logic Pro · “音频设备”设置"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpbb81aca5/mac"
---

# 低延迟监听模式与缓冲区大小

缓冲区大小影响输入和输出时序。低延迟监听模式限制当前乐器和已启用录音通路中的插件附加延迟。

1. 打开 `Logic Pro > 设置 > 音频 > 设备 > I/O 缓冲区大小`。48 kHz 下每个 128 采样缓冲需要 2.67 毫秒。往返延迟还包括转换和驱动开销。

2. 减小缓冲可加快实时响应，增大则让每块数据有更多处理时间。用接口直接监听时，关闭重复的软件监听以免叠入延迟信号。

3. 在 `音频 > 通用` 启用“低延迟监听模式”，设置最高 30 毫秒的“限制”。该值针对整条通路累积的插件延迟。

![48 kHz 下单个缓冲的时长](./assets/diagram.svg)

4. 播放时灰底橙字插槽表示处理已被旁通。受影响通道的发送会关闭。点按需要的监听发送插槽，选择低延迟安全选项。

5. 关闭此模式可听到完整混音通路。项目并轨时该模式不生效。“补偿 > 全部”可在播放时对齐辅助和输出通路。
