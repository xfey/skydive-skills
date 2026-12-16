---
name: audacity-export-audio
title: "导出音频、采样率与元数据"
description: "独立于可编辑项目，设置导出区间、声道布局、格式与标签。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["导出音频", "采样率", "声道", "元数据编辑器"]
sources:
  - title: "Audacity Manual · Export Audio"
    url: "https://manual.audacityteam.org/man/file_export_dialog.html"
  - title: "Audacity Manual · Metadata Tags Editor"
    url: "https://manual.audacityteam.org/man/metadata_editor.html"
  - title: "Audacity Manual · Advanced Mixing Options"
    url: "https://manual.audacityteam.org/man/advanced_mixing_options.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 导出音频、采样率与元数据

整个项目导出遵循静音与独奏状态。片段隐藏边缘不会进入成品。

1. 打开 `文件 > 导出音频` **⌘⇧E**（**Ctrl+Shift+E**）。设置 `文件夹` 和 `格式`。WAV PCM 保存未压缩采样，FLAC 无损压缩，MP3 有损编码。

2. 在 `导出区间` 选 `整个项目` 或 `当前选区`。后者导出选中轨道的指定时段，即使所选轨道已静音也会导出。

3. 按交付要求设 `采样率`，如视频用 48 kHz。另设 PCM 位深或编码质量。导出转换保留源轨原采样率。

![导出区间 选区，声道 双声道输出，格式 WAV · 48 kHz](./assets/diagram.svg)

4. `声道` 可选单声道、立体声或格式支持的 `自定义映射`。要指定布局，点 `配置` 并连接轨道与输出声道。

5. 点 `编辑元数据` 设置艺术家、标题等标签。不同格式支持的字段有差异。确认后点 `导出` 编码文件。
