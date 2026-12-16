---
name: ga4-consent-settings
title: "逐个数据流核对意见征求模式信号"
description: "定位分析存储、广告与个性化意见征求信号缺失的环节。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["诊断与管理", "用户意见征求设置", "Consent Mode", "ad_storage"]
sources:
  - title: "在 Google Analytics 中验证和更新用户意见征求设置"
    url: "https://support.google.com/analytics/answer/14275483?hl=zh-Hans"
  - title: "网站和移动应用中的意见征求模式"
    url: "https://support.google.com/analytics/answer/9976101?hl=zh-Hans"
---

# 逐个数据流核对意见征求模式信号

**管理 → 数据收集和修改 → 用户意见征求设置 → 选择数据流**

1. 打开每个有提醒的数据流。若显示欧洲经济区流量概况，先查看相关比例。网站、Android 和 iOS 的信号可能不同。

2. 在**行为分析意见征求信号**中检查 `analytics_storage`。在**与广告相关的意见征求信号**中分别核对 `ad_storage`、`ad_user_data` 和 `ad_personalization`。

3. 存储项控制 Cookie 访问。其余两个广告信号分别涉及发送用户数据用于广告以及个性化用途。明确拒绝与缺失信号含义不同。

![行为分析 → analytics_storage → 分析 Cookie · 广告存储 → ad_storage → 广告 Cookie · 广告权限 → ad_user_data → ad_personalization](./assets/consent-settings.svg)

4. 在下方检查默认意见征求及 Google 服务设置。需在实际横幅或意见征求平台配置衡量前的默认状态，并随用户选择更新。

5. 在 Tag Assistant 的**意见征求**视图核对初始状态与更新。应用端检查 SDK 集成。数据流通知可能需要 48 至 72 小时才会刷新。
