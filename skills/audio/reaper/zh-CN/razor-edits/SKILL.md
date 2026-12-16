---
name: reaper-razor-edits
title: "媒体与包络的剃刀区域编辑"
description: "跨轨框选后直接移动、复制或伸缩内容，无需预先切开。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["剃刀编辑", "区域选择", "包络", "伸缩"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 125"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=125"
  - title: "REAPER Videos · Razor Editing"
    url: "https://www.reaper.fm/videos.php#dl8OWuMVN8s"
---

# 媒体与包络的剃刀区域编辑

1. 在编排区按 **⌥ 拖动右键**（**Alt 拖动右键**）跨过对象所在轨道。虚线框按轨道和时间选择内容，也包含对象间的空白。

2. **⇧⌥ 拖动右键**（**Shift+Alt 拖动右键**）可追加独立区域。在包络分道上框选可单独处理自动化。框选媒体时检查 `Options > Razor edits > Razor edits in media item lane affect all track envelopes` 是否联动包络。

3. 在框内拖动左键移动内容，**⌘ 拖动**（**Ctrl 拖动**）复制。覆盖其他素材前检查 `Options > Always trim content behind razor edits`。

![两个独立选区](./assets/diagram.svg)

4. 拖边缘可改变选区大小。**⌥ 拖动**（**Alt 拖动**）边缘则伸缩框内内容。再按 **Shift** 可忽略吸附。

5. 默认情况下包络按参数类型匹配。**⌥ 拖动**（**Alt 拖动**）包络区域内部可以跨类型移动，再按 **⌘**（**Ctrl**）则复制。

6. 在框内 **⇧ 点按**（**Shift 点按**）可按边界切开。**⌥ 点按**（**Alt 点按**）取消一个框，**⇧⌥ 点按**（**Shift+Alt 点按**）清除所有框。
