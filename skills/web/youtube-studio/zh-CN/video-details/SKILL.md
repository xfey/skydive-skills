---
name: yt-studio-video-details
title: "复用视频详细信息与添加时间点更正"
description: "复制指定字段、设置源语言，保留原视频并添加内容更正。"
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["详细信息", "更正", "视频语言", "观众群"]
sources:
  - title: "YouTube 帮助 · 上传 YouTube 视频"
    url: "https://support.google.com/youtube/answer/57407?hl=zh-Hans"
  - title: "YouTube 帮助 · 更改已上传视频的语言"
    url: "https://support.google.com/youtube/answer/6304325?hl=zh-Hans"
---

# 复用视频详细信息与添加时间点更正

**创建 → 上传视频 → 详细信息**

- 上传时选**重复使用详细信息**，选择已有视频并只复制相关字段。修改现有视频时进入**内容 → 视频 → 详细信息**。

- **标题**最多 100 个字符，**说明**最多 5000 个字符。替换从旧视频复制来的链接、署名和时间戳。

- 在**观众群**中指定是否面向儿童。年龄限制须单独判断。面向儿童的视频不支持评论、卡片和片尾画面。

![标题 → 最多 100 个字符。说明 → 最多 5000 个字符。更正 → 放在章节之后](./assets/diagram.svg)

- 在**展开 → 视频语言**中选原声语言，供字幕和配音使用。可在**标签**中填写人名或标题的常见误拼。

- 更正内容放在章节列表后，标题须原样写英文 `Corrections:`。另起一行填写时间戳和说明，例如 `0:35 修正后的数值为 42%`。

- 保存详细信息。符合条件时观看者会在对应位置看到更正卡片。未解除的警示或不适宜的内容可能导致此功能不可用。
