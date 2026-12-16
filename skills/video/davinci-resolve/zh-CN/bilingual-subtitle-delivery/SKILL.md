---
name: davinci-resolve-bilingual-subtitle-delivery
title: "字幕设置中的多轨 SRT 外挂与单轨烧录"
description: "无字母版配套导出两条独立字幕文件，审片版只烧录指定语言。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: [字幕, SRT, 双语交付, 烧录, 渲染队列]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 18 剪辑师指南"
    url: "https://documents.blackmagicdesign.com/cn/UserManuals/DaVinci-Resolve-18-Editors-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 187 · Subtitle Controls, p. 4054"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# 字幕设置中的多轨 SRT 外挂与单轨烧录

两种语言各用一条字幕轨道。Text+ 属于画面内容，无法通过字幕设置直接导出为 SRT 条目。

1. 按 **Shift+4** 到 `剪辑` 页，将各个 SRT 导入 `媒体池`，分别拖到独立字幕轨道，对齐节目起点。按语言命名轨道。切换轨道头的眼睛图标，比较首尾字幕。
2. 若首尾都晚了相同时间，选中该语言轨道的全部字幕一起前移。若误差越来越大，核对源剪辑版本和帧率转换。

![两条语言轨道共用节目时间基准](./assets/cues.svg)

3. 按 **Shift+8** 到 `交付`，设置 `单个片段` 母版。展开 `视频 > 字幕设置`，勾选 `导出字幕`，`格式` 选 `作为单独文件`。`导出为` 选 `SRT`，勾选需要的轨道，将母版添加到渲染队列。
4. 烧录时回到剪辑页，只显示目标语言轨道。在 `检查器 > 轨道` 设置字体与换行。SRT 主要保存文字与时间，样式支持有限。
5. 回到 `交付`，另设输出文件名，字幕格式改为 `烧录到视频中`。添加新作业，当前显示的字幕及样式会写进画面。

![两种语言分别外挂，审片版只烧录中文](./assets/jobs.svg)
