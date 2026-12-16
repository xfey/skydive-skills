---
name: reaper-pooled-midi
title: "对象编组与 MIDI 源共享"
description: "用编组联动编排操作，通过共享源同步音符修改。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["共享 MIDI", "对象编组", "解除共享"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 125"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=125"
  - title: "REAPER Videos · Pooled MIDI Items"
    url: "https://www.reaper.fm/videos.php#ZljUFJYg8gk"
  - title: "Cockos · REAPER User Guide 7.86 · p. 133"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=133"
---

# 对象编组与 MIDI 源共享

1. 选中编排区对象，按 **G** 执行 `Item grouping: Group items`。启用 `Enable item and track media/razor edit grouping` 后移动其中一个，成员会保持相对位置。

2. 按 **U** 把所选对象移出组。普通编组中的对象各自保存 MIDI 事件。

3. 在编排区 **⇧⌥⌘ 拖动**（**Ctrl+Shift+Alt 拖动**）MIDI 对象生成共享副本。两个对象引用同一个 MIDI 源。

![两种联动方式](./assets/diagram.svg)

4. 在任一副本中修改音符或控制器，两处事件同步变化。对象位置、修剪边界和版本设置仍可各自调整。

5. 要让粘贴和复制默认共享，在 `Preferences > Media > MIDI` 启用 `Pool MIDI source data when pasting or duplicating media items`。

6. 制作变体时先选一个副本，在 **?** 的 `Main` 运行 `Item: Remove active take from MIDI source data pool (unpool)`，再编辑音符。
