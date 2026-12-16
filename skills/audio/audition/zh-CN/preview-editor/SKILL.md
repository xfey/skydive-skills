---
name: audition-preview-editor
title: "预览编辑器与效果旁路"
description: "应用效果前对照原始和处理后的波形，试听选区的变化。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["预览编辑器", "效果组", "应用"]
sources:
  - title: "在 Audition 中使用效果控件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/effects-controls.html"
  - title: "使用波形编辑器并应用效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/applying-effects-waveform-editor.html"
  - title: "使用可视键盘快捷键和自定义快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/workspace-and-setup/finding-customizing-shortcuts.html"
---

# 预览编辑器与效果旁路

预览编辑器显示兼容效果的预计处理结果，源波形仍可编辑。

1. 在**波形**打开文件，从视图菜单或编辑器工具栏启用**显示预览编辑器**。若按钮隐藏，可在`编辑 > 键盘快捷键`中查找命令。

2. 选择一段音频，在`窗口 > 效果组`插入兼容效果。将**处理**范围设为选区，保留两侧原音。

![源文件 · 原始峰值 · 预览编辑器 · 压低峰值 · 电源 · 旁路 ↔ 已处理](./assets/diagram.svg)

3. 在源波形与预览窗格对照同一组峰值。调节效果增益，观察峰高和瞬态形状的变化。

4. 循环播放选区。切换插槽**电源**试听单个效果，切换主**电源**比较整组效果。比较音色时将试听电平调到相近。

5. 点**应用**才将结果写入波形。单独打开处理类效果时，用其**预览**和**电源**控件先试听再应用。
