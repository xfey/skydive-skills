---
name: audacity-labeled-audio
title: "跨不连续区域编辑已标签音频"
description: "按多个标签批量剪切、复制或分离音频，跳过标签之间的间隙。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["已标签音频", "标签轨", "分离"]
sources:
  - title: "Audacity Manual · Edit Menu: Labeled Audio"
    url: "https://manual.audacityteam.org/man/edit_menu_labeled_audio.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity Manual · Sync-Locked Track Groups"
    url: "https://manual.audacityteam.org/man/sync_locked_track_groups.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 跨不连续区域编辑已标签音频

标签轨上的选区决定处理哪些区域。音轨上的选区决定处理哪些轨道。

1. 在标签轨拖选，完整包住要处理的区域。只覆盖一部分的区域会被忽略。重叠标签按同一区域处理，仅相接的仍分开。

2. 将目标音轨纳入选区。如果只选标签轨，命令会作用于项目中的**全部音轨**。

3. 选 `编辑 > 已标签音频 > 复制` **⌥⇧C**（**Alt+Shift+C**）复制所含音频。`剪切并留出间隙` **⌥⇧X**（**Alt+Shift+X**）保留后续位置。

![三个标签 A · B · C，完整选中两个 A + B，剪切后留空 C 位置不变](./assets/diagram.svg)

4. 本子菜单的 `剪切` **⌥X**（**Alt+X**）与 `删除` **⌥K**（**Alt+K**）会合拢空隙。两组快捷键仅限 `完整`。要保持组内标签同步可启用同步锁定。

5. `编辑 > 已标签音频 > 分离` 既识别点标签也识别区域边界。其 **⌥I**（**Alt+I**）仅限 `完整`。普通 **⌘I**（**Ctrl+I**）则按编辑选区边界分离。
