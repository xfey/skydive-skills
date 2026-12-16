---
name: yt-studio-podcast-rss
title: "RSS 播客导入与分集替换"
description: "验证 Feed，避免重复导入，并重新导入修正后的录音。"
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["频道管理", "RSS Feed", "首次导入", "发布"]
sources:
  - title: "YouTube 帮助 · 使用 RSS Feed 上传播客"
    url: "https://support.google.com/youtube/answer/13525207?hl=zh-Hans"
  - title: "YouTube 帮助 · 发布 RSS 分集或断开关联"
    url: "https://support.google.com/youtube/answer/13973017?hl=zh-Hans"
---

# RSS 播客导入与分集替换

**内容 → 播客 → 详细信息 → 关联 RSS Feed**

- 在支持 RSS 的地区，打开已有节目的 **RSS 设置**，或通过**创建 → 创建新播客**选择提交 RSS Feed 的选项。

- 输入 Feed 网址。到 Feed 中登记的邮箱收取验证码，填入后点击**验证**。该地址由托管服务商管理。

- 选择导入范围。若旧集已在 YouTube 上发布，从最新已有分集之后开始。每个音频文件会与节目封面合成为静态画面视频。

![RSS Feed → 邮箱验证。首次导入 → 私享视频。发布 → 后续分集自动上传](./assets/diagram.svg)

- 首次导入为私享。在**视频**检查版权和创收后，从**播客**发布。通过 **RSS 视频的默认公开范围**控制后续上传。

- 修改 Feed 音频不会更新已有视频。选**播客 → 视频 → ⋮ → 从 RSS Feed 重新上传**会创建新视频，旧视频转为私享并保留原数据。

- 若分集仍在 Feed 中，想隐藏时设为私享。只删除 YouTube 副本可能触发重新导入。在 YouTube 修改元数据不会写回 Feed。
