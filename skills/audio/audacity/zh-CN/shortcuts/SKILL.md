---
name: audacity-shortcuts
title: "标准与完整快捷键集"
description: "检索命令绑定，切换快捷键集，用 XML 保存自定义分配。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["快捷键", "标准", "完整"]
sources:
  - title: "Audacity Manual · Shortcuts Preferences"
    url: "https://manual.audacityteam.org/man/keyboard_preferences.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 标准与完整快捷键集

菜单命令即使没有绑定快捷键也能使用。英文手册用 *Extra* 标出仅完整集提供的键位。

1. 按 **⌘,** 打开 `Audacity > 首选项 > 快捷键`（Windows/Linux 用 **Ctrl+P** 打开 `编辑 > 首选项 > 快捷键`）。

2. 在 `树形` 中输入部分命令名或 +J 查找含 J 的组合键。在 `关键字` 下聚焦 `热键` 后按组合键，查找占用它的命令。

3. 用 `导出` 保存自定义绑定。`默认` 下的 `标准` 已含 `分离` **⌘I**（**Ctrl+I**）。

![分离 标准 + 完整，分离并新建 完整，连接 完整](./assets/diagram.svg)

4. `完整` 还含 `分离并新建` **⌥⌘I**（**Ctrl+Alt+I**）和 `连接` **⌘J**（**Ctrl+J**）。切换会重置分配。

5. 只改一项时选中命令行，在输入框按下组合键后点 `设置`。`清除` 解除绑定，`导入` 可读回 XML。
