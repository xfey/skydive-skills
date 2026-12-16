---
name: premiere-pro-multichannel-stems
title: "多声道混合：直接输出分配与立体声分轨"
description: "将轨道分配至不同立体声对，按需重复路由并在导出时保留声道数。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["多声道", "直接输出分配", "分轨", "音轨混合器"]
sources:
  - title: "在 Premiere 中将音频分配给多个立体声声道"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/advanced-audio-techniques/assign-multiple-audio-channels.html"
  - title: "在 Premiere 中配置音轨输出通道分配"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/pan-or-balance-an-adaptive-track.html"
  - title: "Premiere 导出设置参考"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/overview-of-export-settings.html"
---

# 多声道混合：直接输出分配与立体声分轨

序列输出路由决定文件各声道的内容，硬件映射决定扬声器的监听内容。

1. 按 **Cmd+N**（Windows **Ctrl+N**）。在**新建序列 > 轨道**中将**混合**设为**多声道**。每组立体声输出分配两个声道。

2. 按 **Shift+6** 打开**音轨混合器**，在单声道或标准轨道的输出区点**直接输出分配**。

3. 在**分配立体声对**中，一轨勾 **1+2**，另一轨勾 **3+4**，得到独立分轨。取消不需要的默认分配以防串音。

![四声道输出分配](./assets/controls.svg)

4. 同时勾两对可将一轨送入两组输出。自适应轨道在**轨道分配**矩阵中将各源声道映射到混合轨声道。

5. 逐轨独奏并观察混合轨电平。按 **Cmd+M**（Windows **Ctrl+M**），选支持多声道的格式，令**音频 > 声道**与混合轨声道数一致。多声道混合若需另交立体声版，应单独设置立体声路由。
