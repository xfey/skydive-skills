---
name: audacity-split-join
title: "片段分离、保留空隙与连接"
description: "拆分片段边界，把选区移至新轨，或用静音填充间隙并连接。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["分离", "分离并新建", "连接", "剪切并留下间隙", "删除并留下间隙"]
sources:
  - title: "Audacity Manual · Edit Menu: Audio Clips"
    url: "https://manual.audacityteam.org/man/edit_menu_clip_boundaries.html"
  - title: "Audacity Manual · Edit Menu: Remove Special"
    url: "https://manual.audacityteam.org/man/edit_menu_remove_special.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 片段分离、保留空隙与连接

分离会产生可移动的边界。保留间隙可维持右侧内容的时序。

1. `编辑 > 音频片段 > 分离` **⌘I**（**Ctrl+I**）在光标或选区两端拆开。向外修边可展开各段的隐藏音频。

2. 同一子菜单的 `分离并新建` 将该段移至新轨同一时间并留下空隙。**⌥⌘I**（**Ctrl+Alt+I**）仅限 `完整`。

3. `编辑 > 特殊移除` 下的 `剪切并留下间隙` **⌥⌘X**（**Ctrl+Alt+X**）把移除的音频送入剪贴板，旧称 Split Cut。

![分离 三个片段，移走中段 两段之间留空，连接 一段内含静音](./assets/diagram.svg)

4. `删除并留下间隙` **⌥⌘K**（**Ctrl+Alt+K**）保留剪贴板内容，旧称 Split Delete。两个留空命令均可用 `标准`。

5. 选区覆盖相邻两段的一部分后用 `编辑 > 音频片段 > 连接`。**⌘J**（**Ctrl+J**）仅限 `完整`。间隙变成片段内部的静音。
