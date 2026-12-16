---
name: premiere-pro-remix-music-duration
title: "用 Remix 重排配乐，保留 30 秒广告的原曲收尾"
description: "保持原速重组乐句，对比不同接缝，让尾奏落在落版画面上。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Remix", "合成工具", "配乐", "片段", "变体"]
sources:
  - title: "在 Premiere 中使用 AI 重新混音 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/remix-audio-in-premiere.html"
  - title: "在 Premiere 中使用合成 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/remix-in-premiere.html"
---

# 用 Remix 重排配乐，保留 30 秒广告的原曲收尾

78 秒配乐的开头和结尾都好用，保留两端，将中间重组为 30 秒版本。

1. 用 **M** 标出落版位置。把完整歌曲放到独立音轨，在**窗口 > 基本声音**中标记为**音乐**。
2. 在工具栏长按**波纹编辑工具**，选**合成工具（Remix）**，将配乐右边拖到结束标记。分析完成后，锯齿线表示新接缝。

![保留开头和尾奏](./assets/arrangement.svg)

3. 在**持续时间 > 合成**中输入**目标持续时间 00:00:30:00**。从每处锯齿线前两拍起听，留意重复鼓点或被截断的歌词。
4. 节奏简单时调低**片段**减少接缝，编曲复杂时调高，让算法有更多选择。切换**变体**，找旋律衔接最自然的版本。
5. 结果按乐拍取整，可能相差约 1 秒。先把最后一拍对准落版，再修掉静音或将尾音淡出到精确交付帧。

![按锯齿线逐处试听](./assets/joins.svg)
