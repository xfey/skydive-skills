---
name: premiere-pro-enhance-speech
title: "增强语音：混合量、声源分离与模型选择"
description: "混合增强语音与原声，在支持增强音频的版本中独立调节分离后的声音层。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["增强语音", "增强音频", "基本声音", "对话"]
sources:
  - title: "Premiere 中的增强语音"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/adjust-volume-and-levels/enhance-speech.html"
  - title: "在 Premiere 中对片段应用“增强音频”"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/adjust-volume-and-levels/apply-enhance-audio-to-clips.html"
---

# 增强语音：混合量、声源分离与模型选择

不同版本提供两种语音增强界面。选中剪辑后按可见控件选择路径。

1. 使用**基本声音**工作流时，选时间轴音频，打开**窗口 > 基本声音 > 对话 > 增强语音**，点**增强**启动后台分析。

2. 将**混合量**向原声端移动可保留环境声，向增强端移动可加强语音分离。辅音失真时降低混合量。

3. 支持**增强音频**时，选**窗口 > 属性 > 音频 > 增强音频**。分析分离对话、音乐、环境音及音效。**对话音量**独立于**增强**强度。

![语音增强与声音层控制](./assets/controls.svg)

4. **增强**设为 0% 可保留原始对话音色。用**混响**减少房间反射。设置中**增强语音 V1**本地运行，**V2**使用 Firefly 云处理并消耗生成式积分。

5. 用**拆分为片段**将各层放到独立轨道。分层工作流中，延长超过五秒分析余量时只处理新增部分。
