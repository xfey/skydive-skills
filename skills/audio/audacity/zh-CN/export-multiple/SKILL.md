---
name: audacity-export-multiple
title: "按标签或轨道导出多个文件"
description: "将点标签或区域标签映射为文件，分轨导出并设置编号规则。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["多个文件", "标签", "轨道", "导出音频"]
sources:
  - title: "Audacity Manual · Exporting multiple audio files"
    url: "https://manual.audacityteam.org/man/export_multiple.html"
  - title: "Audacity Manual · Export Audio"
    url: "https://manual.audacityteam.org/man/file_export_dialog.html"
  - title: "Audacity Manual · Label Tracks"
    url: "https://manual.audacityteam.org/man/label_tracks.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 按标签或轨道导出多个文件

点标签标记起点，区域标签限定范围，按轨道拆分则取决于项目的纵向排列。

1. 用 `文件 > 导出音频` **⌘⇧E**（**Ctrl+Shift+E**）。在 `导出区间` 选 `多个文件`，设置目标目录和格式。

2. 在 `分割文件，基于` 选 `标签`。将最上方标签轨放到待混音频下方。只有这条标签轨提供分段边界。

3. 点标签输出至下一点或音频结尾。开启 `包含在第一个标签之前的音频` 可保留开头一段。区域标签只输出各自范围。

![标签起点 A · 0 秒 / B · 5 秒，第一个文件 01-A.wav · 0–5 秒，第二个文件 02-B.wav · 5–9 秒](./assets/diagram.svg)

4. 改选 `轨道` 可按可听音轨各出一个文件。`修剪第一个片段前的空白区域` 会去掉开头空白。要分轨对齐则保持关闭。

5. `使用标签/轨道名` 沿用原名。`在标签/轨道名前编号` 得到 01-A、02-B。`在文件名前缀之后用数字编号` 改用统一前缀和序号。
