---
name: fl-studio-project-files
title: "工程数据文件夹与未使用的剪辑"
description: "收集采样，指定工程录音目录，清理未使用的音频剪辑通道。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["工程数据文件夹", "清除未使用的音频剪辑", "FLP"]
sources:
  - title: "Image-Line · Project general settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/songsettings_settings.htm"
  - title: "Image-Line · Tools menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_tools.htm"
  - title: "Image-Line · File menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_file.htm"
---

# 工程数据文件夹与未使用的剪辑

1. 打开【选项 > 工程常规设置 > 工程数据文件夹】。相对于工程文件存储会使用关联 FLP 名称的目录，指定文件夹则采用固定位置。

2. 在保存对话框选择创建新工程文件夹，将录音、渲染音频和切片保存在工程旁。文件管理选择复制可保留旧位置的文件。

3. 选择将使用的采样复制到工程文件夹，收集外部音色库引用的采样。普通 FLP 可能仍依赖自身目录之外的路径。

![工程文件夹 → 音频与渲染 · 收集 → 复制用到的采样 · 清理 → 保留使用中的剪辑](./assets/diagram.svg)

4. 清理前用【文件 > 保存新版本】（**⌘N**，**Ctrl+N**），保留带旧通道列表的编号版本。

5. 【工具 > 宏 > 清除未使用的音频剪辑】从工程移除既未放入播放列表也没有音符数据的音频剪辑通道。磁盘源文件保留。
