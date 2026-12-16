---
name: premiere-pro-caption-track-styling
title: "字幕轨道：分段、轨道样式与导出选项"
description: "设置字幕长度与间隙，复用轨道样式，选择烧录字幕或导出 SRT 独立文件。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["字幕", "轨道样式", "SRT", "烧录", "语音转文本"]
sources:
  - title: "使用 Premiere 中的“语音转文本”自动转录视频 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-captions/auto-transcribe-video-using-speech-to-text.html"
  - title: "在 Premiere 中创建字幕 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-captions/create-captions.html"
  - title: "在 Premiere 中创建和自定义字幕样式 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-captions/create-styles-for-captions.html"
  - title: "Premiere 导出设置参考 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/overview-of-export-settings.html"
  - title: "在 Premiere 中导出字幕轨道 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/export-caption-tracks.html"
  - title: "New Captioning Workflow in Adobe Premiere Pro 2021 v. 15.0 — Premiere Gal"
    url: "https://premieregal.com/blog/2021/3/12/new-captioning-workflow-in-adobe-premiere-pro-2021-v-150"
  - title: "在 Premiere 中创建单字字幕"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-captions/create-single-word-captions.html"
---

# 字幕轨道：分段、轨道样式与导出选项

转录稿提供带时间的词句。生成后，字幕片段的文字、时间和外观可以独立编辑。

1. 打开**窗口 > 文本**，切到**转录稿**。若成片还没有文稿，从面板菜单选**生成静态转录稿**，选实际语言后点**转录**。

2. 选**字幕 > 根据转录文本创建字幕**，设置最大字符数、最短持续时间、帧间隙及单行或双行。支持逐词字幕时可选**题注偏好设置 > 布局 > 单个单词**，再点**创建字幕**。

![两个字幕片段之间的帧间隙](./assets/breaks.svg)

3. 在**文本 > 字幕**中拆分或合并片段以改变分段，拖字幕轨道上的片段边缘修剪时间。只插入换行时，两行共用起止时间。

4. 选一条字幕，在**属性 > 外观**试白色**填充**和 3 像素深色**描边**。在**对齐和变换**选底部居中，再选**轨道样式 > 创建样式 > 保存到项目**。

5. 按 **Cmd+M**（Windows **Ctrl+M**）。在**字幕 > 导出选项**中，**将字幕烧录到视频中**会把样式渲染进画面。选**创建独立字幕文件**，**文件格式**设为 **.srt**，保留文字和时间，样式支持有限。

![外挂与烧录输出](./assets/before-after.png)
