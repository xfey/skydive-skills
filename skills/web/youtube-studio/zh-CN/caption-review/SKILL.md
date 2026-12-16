---
name: yt-studio-caption-review
title: "自动字幕校订与外部审校"
description: "纠正识别错误，交换带时间码的字幕文件并发布审校版本。"
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动字幕", "复制并修改", "SBV", "SRT"]
sources:
  - title: "YouTube 帮助 · 修改或移除字幕"
    url: "https://support.google.com/youtube/answer/2734705?hl=zh-Hans"
  - title: "YouTube 帮助 · 支持的字幕文件"
    url: "https://support.google.com/youtube/answer/2734698?hl=zh-Hans"
  - title: "YouTube 帮助 · 字幕编辑者权限"
    url: "https://support.google.com/youtube/answer/11983512?hl=zh-Hans"
---

# 自动字幕校订与外部审校

**字幕 → 视频 → 自动字幕轨道 → 复制并修改**

- 自动字幕选**复制并修改**。点击**继续**可能覆盖该语言已有草稿。手动字幕直接选**修改**。

- 点选字幕行，校正人名、数字、说话人切换和声音提示。若看不到两个时间框，打开**修改时间**。

- 设置每条起止时间并连播相邻几行。剪辑后核查最后一条。点击**发布**会为自动字幕创建修订轨道。

![自动字幕 → 建立副本。草稿 → 校订文字与时间。已发布 → 下载文件](./assets/diagram.svg)

- 离线审校可用轨道菜单的**下载**，或**修改 → 选项 → 下载字幕**。若提供格式选项，选择 `.sbv` 或 `.srt`，保持 UTF-8 编码。

- 公开社区字幕投稿功能已停用。可与审校者交换文件，或在**设置 → 权限 → 邀请**中授予字幕编辑者权限。

- 在相同语言下用**上传文件**导入含时间码的回稿。发布前将首尾时间戳与当前剪辑版本核对。
