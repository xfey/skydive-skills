---
name: yt-studio-auto-dubbing
title: "多语种自动配音与发布前检查"
description: "控制自动生成的语言音轨，逐条审核后再发布。"
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["多语言", "允许自动配音", "检查", "发布"]
sources:
  - title: "YouTube 帮助 · 使用多语种自动配音"
    url: "https://support.google.com/youtube/answer/15569972?hl=zh-Hans"
  - title: "YouTube 帮助 · 更改已上传视频的语言"
    url: "https://support.google.com/youtube/answer/6304325?hl=zh-Hans"
---

# 多语种自动配音与发布前检查

**设置 → 频道 → 高级设置 → 多语种自动配音**

- 在符合条件的频道启用**允许多语种自动配音**。在**内容 → 视频 → 展开**中核对视频语言，帮助系统判断原声。

- 勾选**在发布前手动检查配音**。若提供范围选项，选所有语言或仅实验性语言，然后保存。

- 进入**语言 → 视频**，找到目标语言的自动配音。用预览检查人名、习语、数字和同步情况。

![允许自动配音 → 频道默认值。检查 → 分语言试听。发布 → 上线单条配音](./assets/diagram.svg)

- 在对应行发布合格版本。**取消发布**可隐藏配音并允许稍后重新发布，删除则会移除音轨。

- 自动配音无法逐句编辑。要替换时先删除，然后用**配音 → 添加 → 选择文件**上传完整录音。

- 原语言不支持、语音过少、语速过快或存在 Content ID 版权主张都可能导致无法生成配音。字幕需另行设置。
