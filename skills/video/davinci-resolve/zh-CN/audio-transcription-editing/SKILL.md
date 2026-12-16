---
name: davinci-resolve-audio-transcription-editing
title: "音频转录与基于文本的时间线剪辑"
description: "按转录文字标记源区间，组合选段，再切到时间线转录模式联动剪辑。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Studio", "音频转录", "文本剪辑", "子片段"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 848–862"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=848"
---

# 音频转录与基于文本的时间线剪辑

Studio 中的源转录文字选区对应媒体范围。时间线模式会将剪辑操作同步到时间线。

1. 按 **Shift+4** 到剪辑页，在媒体池选片段，右键 → `AI 工具 > 音频转录 > 转录`。识别语言不准时按 **Shift+9** 在 `字幕与转录 > 转录设置` 指定语言。

2. 在转录窗口拖选文字。点击单词按 **X** 选择整句，连点三次选择整段。选区会设置对应的入点与出点。

3. 右键点击所选文字 → `编辑` 可修正文字，声音保持不变。用 `创建子片段` 将源区间保存在媒体池。

![文字选区决定源入出点，插入后可用时间线文字联动剪辑](./assets/diagram.svg)

4. 用 `插入` 从时间线入点插入，`附加到尾部` 接到末尾，`叠加` 放到更高的视频轨道。

5. 先转录时间线所用的源片段。点击转录窗口中的时间线图标。在此剪切、复制、粘贴或删除段落会编辑时间线上对应区间。
