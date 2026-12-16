---
name: powertoys-paste-files
title: "用高级粘贴创建文件并转码媒体"
description: "按剪贴板数据类型选择输出操作，直接粘贴到文件夹。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["高级粘贴", "粘贴为文件", "转码"]
sources:
  - title: "高级粘贴 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/advanced-paste"
---

# 用高级粘贴创建文件并转码媒体

按剪贴板数据类型选择输出操作，直接粘贴到文件夹。

1. 启用 **PowerToys 设置 > 高级粘贴 > 操作 > 粘贴为文件**。复制内容，将焦点移到能接收文件的资源管理器文件夹。

2. 按 **Win+Shift+V**。文本选**粘贴为 .txt 文件**，含链接和格式的浏览器内容选**粘贴为 .html 文件**。

3. 剪贴板位图选**粘贴为 .png 文件**，文件名自动生成。若要将字符插入文本框，可用**图像转文本**识别。

![文字 — TXT · HTML → 位图 — PNG → 媒体 — MP3 · MP4](./assets/diagram.svg)

4. 启用**转码音频/视频**并复制媒体文件。MP3 可提取音频或视频中的声音，MP4 使用 H.264 编码视频，有音轨时使用 AAC。

5. 在**操作**下分别绑定 MP3 和 MP4 快捷键。调用前先聚焦目标文件夹，让生成的文件有可粘贴的位置。
