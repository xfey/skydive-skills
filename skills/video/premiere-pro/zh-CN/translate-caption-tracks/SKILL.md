---
name: premiere-pro-translate-caption-tracks
title: "翻译字幕并排布中英双语轨道"
description: "沿用原字幕时间翻译新轨，错开双语位置，分语言交付外挂字幕。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["翻译字幕", "双语字幕", "SRT", "轨道样式"]
sources:
  - title: "Premiere 中的翻译字幕功能 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-captions/translate-captions.html"
  - title: "在 Premiere 中创建和自定义字幕样式 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-text-images/insert-captions/create-styles-for-captions.html"
  - title: "在 Premiere 中导出字幕轨道 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/export-caption-tracks.html"
---

# 翻译字幕并排布中英双语轨道

原文与译文各占一条轨道，便于独立换行、设样式和导出。

1. 将已定时的 SRT 从**项目**拖到时间轴对应起点。对照靠后的一句，若偏差逐渐变大，先修正时间再翻译。
2. 打开**窗口 > 文本**，在**字幕**中激活原文轨，点**翻译字幕**，选目标语言后点**翻译**。云端翻译完成后会新增一条轨道。

![两种语言沿用同一时间点](./assets/languages.svg)

3. 点亮两轨眼睛图标。激活译文轨后在**文本**中修订，合并拆散的人名，长句按语义换行。
4. 原文放底部居中。在**属性 > 对齐和变换**将译文抬到最长原文上方。只给译文轨执行**重新定义样式 > 轨道上的所有字幕**。
5. 分文件交付时按 **Cmd+M**（Windows **Ctrl+M**），在**字幕**里每次选一轨，分别导出 film.en.srt 和 film.zh-CN.srt。

![双语字幕分行排布](./assets/before-after.png)
