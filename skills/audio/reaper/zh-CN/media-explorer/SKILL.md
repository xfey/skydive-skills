---
name: reaper-media-explorer
title: "媒体浏览器试听、数据库与采样器载入"
description: "跨文件夹检索，按工程速度试听循环，把选区送入采样器。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["媒体浏览器", "速度匹配", "数据库", "采样器"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 89"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=89"
  - title: "REAPER Videos · The Media Explorer"
    url: "https://www.reaper.fm/videos.php#G003L7RrZVE"
---

# 媒体浏览器试听、数据库与采样器载入

1. 按 **⌥⌘X**（**Ctrl+Alt+X**）打开 `View > Media Explorer`。右键点快捷栏空白处，选 `Create new database…` 并命名。

2. 把文件或文件夹拖到数据库名称上，建立路径索引。选中数据库，在搜索栏输入 `kick NOT loop` 等条件缩小结果范围。

3. 选文件开始试听，在波形上拖选局部。启用 `Tempo match`。若识别拍速相差一倍，尝试半速或倍速匹配。

![从文件到乐器](./assets/diagram.svg)

4. 用 `Pitch` 按半音移调，`Rate` 调速度。启用 `Preserve pitch when tempo-matching or changing play rate` 可使变速时音高不变。

5. 若要生成编排对象，检查 `Apply preview pitch/rate to inserted media item`，再把试听选区拖到轨道。此选项决定是否带入试听调整。

6. 要用 MIDI 触发，右键点文件，选 `Insert into sample player > Insert sample player on a new track` 加载 `ReaSamplOmatic5000`。`Reuse active sample player` 可复用当前实例。
