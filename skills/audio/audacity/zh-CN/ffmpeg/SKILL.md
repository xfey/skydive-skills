---
name: audacity-ffmpeg
title: "FFmpeg 库检测与格式支持"
description: "连接兼容的共享库，导入更多媒体流并导出支持的编码格式。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["FFmpeg 库版本", "导入", "导出音频"]
sources:
  - title: "Audacity Manual · Libraries Preferences"
    url: "https://manual.audacityteam.org/man/libraries_preferences.html"
  - title: "Audacity Manual · File Menu: Import"
    url: "https://manual.audacityteam.org/man/file_menu_import.html"
  - title: "Audacity Manual · Export Audio"
    url: "https://manual.audacityteam.org/man/file_export_dialog.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# FFmpeg 库检测与格式支持

Audacity 通过 FFmpeg 库扩展编解码支持。仅安装命令行可执行程序可能仍缺少所需格式。

1. 打开 `Audacity > 首选项 > 库`（**⌘,**）或 Windows/Linux 的 `编辑 > 首选项 > 库`（**Ctrl+P**）。查看 `FFmpeg 库版本`。

2. 安装与应用架构匹配且受 Audacity 支持的版本并重启。Linux 发行版可能已随 Audacity 包提供所需库。

3. 若未自动识别，点 `定位`，找到 libavformat 共享库。macOS 通常为 .dylib，Windows 为 avformat DLL，Linux 为 .so。

![媒体流 容器，FFmpeg 库 libavformat，项目音频 解码采样](./assets/diagram.svg)

4. 用 `文件 > 导入 > 音频` **⌘⇧I**（**Ctrl+Shift+I**）解码支持的文件。视频容器只导入音频。

5. 在 `文件 > 导出音频` 展开 `格式`，选可用的 FFmpeg 格式，如 M4A/AAC。编码器是否可用取决于安装的构建版本。
