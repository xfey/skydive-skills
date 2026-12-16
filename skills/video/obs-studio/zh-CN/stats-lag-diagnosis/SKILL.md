---
name: obs-studio-stats-lag-diagnosis
title: "统计面板与丢帧定位"
description: "用独立计数器与每帧时间预算区分渲染漏帧、编码跳帧和网络丢帧。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["统计", "由于渲染延迟错过的帧", "由于编码延迟跳过的帧", "丢弃的帧(网络)"]
sources:
  - title: "Encoding Performance Troubleshooting"
    url: "https://obsproject.com/kb/encoding-performance-troubleshooting"
  - title: "Stream Connection Troubleshooting"
    url: "https://obsproject.com/kb/stream-connection-troubleshooting"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 统计面板与丢帧定位

一帧画面要经过合成、编码和传输。不同阶段计数器增加，对应的瓶颈也不同。

1. 用`停靠窗口 > 统计`打开停靠面板，或用`视图 > 统计`打开独立窗口。若有`重置统计数据`可先清零，在相同时段比较计数。**1000 / 帧率** 即每帧毫秒数，60 fps 为 16.7 ms，30 fps 为 33.3 ms。

2. `由于渲染延迟错过的帧`增加说明合成超时。对比`渲染帧平均时间`与每帧预算。可限制游戏帧率、简化叠加效果或减轻画布负载。平均值可能掩盖尖峰。

3. 渲染稳定而`由于编码延迟跳过的帧`增加时，可选更快预设、减少同时编码路数、使用硬件编码或降低输出分辨率。

![渲染、编码与网络传输分别可能发生帧损失](./assets/diagram.svg)

4. `丢弃的帧(网络)`统计直播传输损失。对比`码率`与持续上行能力，尝试其他推流服务器或降低直播码率。本地录制不经过此网络环节。

5. 多个计数同时上升时，先排查渲染，再比较单独录制和同时直播。每次测量只改一个参数，定位受限阶段。
