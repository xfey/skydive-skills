---
name: davinci-resolve-adr-cues-recording
title: "Fairlight ADR 提示列表、引导音路由与分层录音"
description: "定义提示范围，分配录音输入和倒数提示音，再分层录制和试听多个镜次。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["ADR", "录制源", "引导轨", "提示", "镜次"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3763–3771"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3763"
---

# Fairlight ADR 提示列表、引导音路由与分层录音

ADR 按时间码提示列表重复录制同一区间。预卷播放入点前的内容，后卷延续出点之后的播放。

1. 按 **Shift+7** 到 Fairlight 页，打开 `ADR > 设置`。先选录制轨道（Record Track），解锁录制源后指定麦克风输入。引导轨道（Guide Track）选原录音。

2. 预卷先设 **3 秒**。使用 `邻近入点提示音` 时打开 `Fairlight > 分配输入/输出`，将系统信号发生器的提示音分配到监听音频输出。

3. 在时间线上按 **I**、**O** 标记范围。到 `ADR > 列表` 点击新建提示，填入台词和角色。修改提示时间码即可改变重复区间。

![预卷与后卷之间同一录制范围内的多个镜次](./assets/diagram.svg)

4. 在录制面板选择提示，用排练熟悉时间。点击录制按已启用的提示录一遍。再次录制会在同一区间叠加新镜次。

5. 在镜次列表选中录音并点击播放，可用星级标记备选项。回听时若原声盖住新录音，静音引导轨。
