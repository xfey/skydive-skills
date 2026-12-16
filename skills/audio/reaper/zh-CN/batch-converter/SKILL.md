---
name: reaper-batch-converter
title: "批量文件与对象转换及通道格式"
description: "用同一套命名、处理和重采样设置批量转换文件或选中对象。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["批量转换", "采样率", "通道", "效果"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 423"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=423"
  - title: "REAPER Videos · The Batch/File Item Converter"
    url: "https://www.reaper.fm/videos.php#utvZdKixbsc"
---

# 批量文件与对象转换及通道格式

1. 选 `File > Batch File/Item Converter`。按 **?**，在 `Main` 找到 `File: Batch file converter`。用 `Find shortcut…` 查询 **⇧⌘F**（**Ctrl+Shift+F**），空闲时可点 `Add…` 绑定。

2. 磁盘文件选 `Add > Add files…`，编排区选中对象选 `Add selected media item(s)`。按采样率或通道排序可识别不同源格式。

3. 指定目标文件夹，用 `$source-converted` 区分输出文件名。`Overwrite original files` 会原地替换源文件。

![通道转换](./assets/diagram.svg)

4. `Channels` 选 `Source` 保留各自声道布局。单声道模式将两声道混合，拆分立体声则生成左右两个单声道文件。

5. 改变采样率时指定目标采样率和重采样模式。选输出格式、位深或编码质量。启用 `Use FX` 可共用一条效果链。

6. 在 `Postprocess…` 设置响度、首尾修剪与填充。查看输出预览，点显示对象数量的 `Convert all` 开始转换。
