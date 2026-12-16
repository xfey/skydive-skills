---
name: audition-silence-diagnostics
title: "标记音频、删除静音与多轨拆分"
description: "设定电平和时长阈值，再标记内容、缩短间隔或原位拆分剪辑。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["诊断", "删除静音", "标记音频", "截除静音"]
sources:
  - title: "Adobe Audition 中的诊断效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/diagnostics-effects-waveform-editor-only.html"
  - title: "移除录音中的静音 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/importing-recording-and-playing/strip-silence.html"
  - title: "在 Audition 中使用标记 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/markers.html"
---

# 标记音频、删除静音与多轨拆分

静音和有效音频分别判断，可避免把一句话中的短暂低谷误判成分隔点。

1. 在波形中打开`窗口 > 诊断`，选**标记音频**或**删除静音**。展开**设置**，用**查找电平**估算阈值。

2. 将**定义静音为**的电平设在最轻有效声以下，并指定最短持续时间。**定义音频为**设在底噪之上，时长足以忽略孤立轻响。

![查找电平 · 静音持续时间 · 标记音频 · 保留时间位置 · 缩短静音 · 收拢过长间隔](./assets/diagram.svg)

3. **扫描**列出区间。在**标记音频**中选**全部标记**，即可在**标记**面板按范围导出，保持原时序。

4. 在**删除静音 > 修复依据**中，**缩短静音**保留指定毫秒数，**删除静音**将区间静音并保留文件长度。

5. 多轨中选`效果 > 诊断 > 删除静音（处理）`。**拆分静音**让切开的片段保持选中，**截除静音**直接从轨道移除这些片段。
