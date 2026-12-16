---
name: premiere-pro-media-encoder-batch
title: "Media Encoder 队列：编码预设与单源多输出"
description: "批量发送序列，为每个源追加输出格式或替换已有输出行的设置。"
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

# Media Encoder 队列：编码预设与单源多输出

一个队列源可对应多条输出，每条输出独立设置格式、预设、文件名和启用状态。

1. 选中序列按 **Cmd+M**（Windows **Ctrl+M**），设置**格式**、画面尺寸、帧率、比特率和音频参数，可将这些设置一起保存为预设。

2. 点**预设**旁的**保存预设**。在**项目**多选序列，执行**文件 > 导出 > 发送到 Adobe Media Encoder**。

![H.264 预设参数示例](./assets/review.svg)

3. 在 Media Encoder 的**队列**展开源，选中多条已有输出，应用保存的预设即可一并修改。

4. 从**预设浏览器**将预设拖到**源名称**上追加输出。拖到已有输出行则替换该行设置。

5. 点每行**输出文件**指定不同路径。禁用某行可跳过它并保留设置，点**启动队列**开始编码。

![每个序列对应两行输出](./assets/queue.svg)
