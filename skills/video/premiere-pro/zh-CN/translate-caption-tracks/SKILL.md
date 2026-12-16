---
name: premiere-pro-translate-caption-tracks
title: "翻译字幕：语言轨道、位置与 SRT 导出"
description: "翻译已有定时字幕轨道，分语言控制位置、样式与外挂文件。"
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

# 翻译字幕：语言轨道、位置与 SRT 导出

翻译会按原字幕时间新建轨道。每条轨道可独立换行、设置样式。

1. 将已定时的 SRT 从**项目**拖到时间轴对应起点。对照靠后的一句，若偏差逐渐变大，先修正时间再翻译。

2. 打开**窗口 > 文本**，在**字幕**中激活原文轨，点**翻译字幕**，选目标语言后点**翻译**。云端翻译完成后会新增一条轨道。

![两种语言沿用同一时间点](./assets/languages.svg)

3. 用轨道眼睛图标控制可见性。激活对应轨道后在**文本**编辑。译文长度不同时，可重新换行或拆分字幕。

4. 原文放底部居中。在**属性 > 对齐和变换**将译文抬到最长原文上方。只给译文轨执行**重新定义样式 > 轨道上的所有字幕**。

5. 按 **Cmd+M**（Windows **Ctrl+M**），在**字幕**中每次选一条语言轨，选**创建独立字幕文件**并指定 SRT 格式。用语言后缀区分文件。

![双语字幕分行排布](./assets/before-after.png)
