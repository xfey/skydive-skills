---
name: audacity-labels
title: "点标签、区域标签与文本交换"
description: "停止或播放时放置标记，调整边界并通过文本交换标签时间。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["标签轨", "标签编辑器", "导出标签", "TXT"]
sources:
  - title: "Audacity Manual · Label Tracks"
    url: "https://manual.audacityteam.org/man/label_tracks.html"
  - title: "Audacity Manual · Label Editor"
    url: "https://manual.audacityteam.org/man/labels_editor.html"
  - title: "Audacity Manual · Edit Menu: Labels"
    url: "https://manual.audacityteam.org/man/edit_menu_labels.html"
  - title: "Audacity Manual · File Menu: Export Other"
    url: "https://manual.audacityteam.org/man/file_menu_export_other.html"
  - title: "Audacity Manual · File Menu: Import"
    url: "https://manual.audacityteam.org/man/file_menu_import.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 点标签、区域标签与文本交换

点标签记录一个瞬间。区域标签保存两个边界，单击文字可调回对应区间。

1. 单击定位或拖出一段，再用 `编辑 > 标签 > 为选区添加标签` **⌘B**（**Ctrl+B**）。输入标签名后按回车。

2. 播放或录音时按 **⌘.**（**Ctrl+M**）执行 `在播放位置添加标签`。即使编辑光标在别处，标记也落在移动的播放头处。

3. 拖动点标签的箭头可展开为区域。按住 Shift 拖边界手柄可平移标签并保持长度。

![点 A 2 → 2 秒，区域 B 4 → 7 秒，TXT 行 起点 · 终点 · 文字](./assets/diagram.svg)

4. 在 `编辑 > 标签 > 标签编辑器` 表格中编辑文字与时间边界。起止时间相同表示点标签。

5. `文件 > 导出其他 > 导出标签` 将所有标签轨写入 TXT。基本行依次为起点秒数、终点秒数、文字，以制表符分隔。用 `文件 > 导入 > 标签` 读回。
