---
name: premiere-pro-caption-track-styling
title: "统一字幕轨道样式并分别交付硬字幕与 SRT"
description: "从转录稿分行断句，保存轨道样式，再分别输出画内字幕和可切换的外挂文件。"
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
---

# 统一字幕轨道样式并分别交付硬字幕与 SRT

画面锁定后交付两版，一版带样式供审片，另一版是干净母版加外挂字幕。

1. 打开**窗口 > 文本**，切到**转录稿**。若成片还没有文稿，从面板菜单选**生成静态转录稿**，选实际语言后点**转录**。
2. 选**字幕 > 根据转录文本创建字幕**。从**字幕默认**开始，设双行，间隙 2 帧。每行可从中文 16 字或英文 38 字符试起，点**创建字幕**。

![按分句切分字幕](./assets/breaks.svg)

3. 在**文本**面板按分句拆长字幕。在字幕轨上拖片段边缘对齐语音，姓名不要跨行。
4. 选一条字幕，在**属性 > 外观**试白色**填充**和 3 像素深色**描边**。在**对齐和变换**选底部居中，再选**轨道样式 > 创建样式 > 保存到项目**。
5. 按 **Cmd+M**（Windows **Ctrl+M**），在**字幕 > 导出选项**选**将字幕烧录到视频中**交付审片版。干净版选**创建独立字幕文件**，**文件格式**设为 **.srt**。SRT 保留文字与时间，无法完整复现轨道样式。

![外挂版与审片版的画面](./assets/before-after.png)
