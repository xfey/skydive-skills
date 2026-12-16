---
name: fl-studio-zipped-package
title: "压缩循环包与工程版本"
description: "将 FLP 与引用的采样一起归档，区分插件依赖与已收集的媒体。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["压缩循环包", "归档", "保存新版本"]
sources:
  - title: "Image-Line · Project file formats"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/fformats_project.htm"
  - title: "Image-Line · File menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_file.htm"
  - title: "Image-Line · Project general settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/songsettings_settings.htm"
---

# 压缩循环包与工程版本

1. 选择【文件 > 导出 > 压缩循环包】，或用【文件 > 另存为】（**⇧⌘S**，**Ctrl+Shift+S**）选择压缩工程格式。

2. .zip 包含 FLP 和引用的采样文件。工程数据保留样式、路由与插件状态。打包前应重新定位缺失采样。

3. 插件程序和专用乐器音色库仍需另装。将依赖 AU 的声部转到 Windows 时，可把相关播放列表轨道合并成音频并包含这些剪辑。

![FLP → 采样引用 · ZIP → 工程与采样 · 插件 → 单独安装](./assets/diagram.svg)

4. 使用【文件 > 打开】（**⌘O**，**Ctrl+O**）可直接打开压缩包。要使用普通目录，可解压并打开与采样放在一起的 FLP。

5. 编辑时用保存新版本生成编号 FLP。增加媒体后重新导出压缩包，旧 ZIP 仍保留原内容。
