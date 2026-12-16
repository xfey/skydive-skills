---
name: premiere-pro-media-encoder-batch
title: "用自定义预设批量排队输出审片版和母版"
description: "保存审片编码预设，把多条序列送入 Media Encoder，并为每个源追加母版输出。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Media Encoder", "批量导出", "H.264", "ProRes", "预设"]
sources:
  - title: "在 Premiere 中创建并保存自定义预设 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/create-and-save-custom-presets.html"
  - title: "在 Premiere 中导出到 Adobe Media Encoder | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/export-directly-to-adobe-media-encoder.html"
  - title: "Premiere 导出设置参考 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/overview-of-export-settings.html"
  - title: "使用 Media Encoder 对视频和音频进行编码与导出操作 | Media Encoder"
    url: "https://helpx.adobe.com/cn/media-encoder/desktop/encoding-and-exporting/encode-export-video-audio.html"
---

# 用自定义预设批量排队输出审片版和母版

三集节目共交付六个文件。队列中每集只占一个源，每个源下放两条输出。

1. 选中序列按 **Cmd+M**（Windows **Ctrl+M**）。**格式**选 H.264。1080p25 SDR 审片版可试 **VBR，1 次**、目标 **10 Mbps**、AAC 立体声 **48 kHz**。
2. 点**预设**旁的**保存预设**，命名 Review-1080p25。回到**项目**选三条序列，执行**文件 > 导出 > 发送到 Adobe Media Encoder**。

![可复用的 SDR 审片预设](./assets/review.svg)

3. 在 Media Encoder 的**队列**中选现有输出行，应用 Review-1080p25。直接发送可能使用默认预设，逐行查看**格式**与**预设**。
4. 从**预设浏览器**把 QuickTime Apple ProRes 422 预设拖到每个**源名称**上追加母版。若拖到已有输出行，则会替换该行的编码设置。
5. 点**输出文件**分别指定 Review/E01.mp4 和 Master/E01.mov 等路径。母版尺寸、帧率与源一致，确认共六条输出启用后点**启动队列**。

![每个源输出审片版和母版](./assets/queue.svg)
