---
name: reaper-mouse-modifiers
title: "鼠标修饰键、上下文与手势"
description: "仅更改指定命中区域和手势，保留相邻区域的拖动行为。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["鼠标修饰键", "上下文", "拖动", "鼠标映射"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 310"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=310"
  - title: "REAPER Videos · The Best Mouse Modifiers - You Didn't Know - Part 1"
    url: "https://www.reaper.fm/videos.php#miPeqs0m3rM"
---

# 鼠标修饰键、上下文与手势

1. 打开 `Preferences > Editing Behavior > Mouse Modifiers`。`Context` 的两个选择器分别指定指针指向的区域和操作手势。

2. 选 `left drag`，比较 `Media item` 和 `Media item edge`。默认按 **⌥**（**Alt**）拖主体会滑移内容，拖边缘会伸缩。

3. 要设框选，选 `Arrange view` 和 `right drag`。找到分配给 `Select razor edit area` 的按键。移动已有选框使用另一上下文。

![相同修饰键，不同位置](./assets/diagram.svg)

4. 双击修饰键所在行，选择行为和忽略吸附等变体。修改默认行会改变不按修饰键时的手势。

5. 在支持的点按上下文里选 `Action list…` 可指定命令或自定义动作。拖动上下文提供连续鼠标行为。点 `Apply` 生效。

6. 改键前用 `Import/Export` 保存鼠标映射。选择恢复当前上下文默认值时，只重置这一组分配。
