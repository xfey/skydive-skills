---
name: audition-premiere-roundtrip
title: "Premiere 片段与序列往返编辑"
description: "发送单个渲染片段或可编辑序列到 Audition，再返回混音或对齐的分轨。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Premiere", "在 Adobe Audition 中编辑", "动态链接", "分轨"]
sources:
  - title: "在 Audition 中编辑 Premiere 音频片段 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/use-premiere-with-other-apps/working-with-other-adobe-applications/edit-premiere-audio-clips-in-audition.html"
  - title: "在 Audition 中编辑 Premiere 序列 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/use-premiere-with-other-apps/working-with-other-adobe-applications/edit-premiere-sequences-in-audition.html"
  - title: "将视频应用程序与 Adobe Audition 结合使用 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/video-and-surround-sound/video-applications.html"
---

# Premiere 片段与序列往返编辑

保存渲染片段会更新其时间线引用。序列则作为单独的多轨会话打开，通过专用命令传回。

1. 在 Premiere 选`编辑 > 在 Adobe Audition 中编辑 > 片段`。**在 Adobe Audition 中编辑片段**会渲染替换波形并保留源文件。在波形中编辑，按 **⌘S**（Ctrl+S）更新 Premiere。

2. 要传递多轨，选序列并用`编辑 > 在 Adobe Audition 中编辑 > 序列`。指定**路径**，将**选择**设为整个序列或序列入点/出点。

![片段 · 渲染 WAV → 保存 · 序列 · 多轨会话 · 导出到 Premiere · 等长分轨](./assets/diagram.svg)

3. 画面选**通过 Dynamic Link 发送**，或用**导出 DV 预览视频**渲染参考画面。纯音频选**无**。**音频手柄**在两端保留可编辑余量。

4. 在 Audition 选`多轨 > 导出到 Adobe Premiere`。用**按资源导出每个轨道或总线**生成等长分轨，或用**混音会话为**生成单个文件。

5. 启用**在 Adobe Premiere 中打开**或在 Premiere 导入导出的 XML。在**复制 Adobe Audition 轨道**中用**复制到活动序列**指定起始目标轨道。
