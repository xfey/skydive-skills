---
name: ga4-data-streams
title: "网站与应用数据流及衡量 ID"
description: "核对 Google 代码的网站目标，或通过 Firebase 注册移动应用。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据收集", "数据流", "添加数据流", "衡量 ID"]
sources:
  - title: "为网站和/或应用设置 Google Analytics"
    url: "https://support.google.com/analytics/answer/9304153?hl=zh-Hans"
  - title: "查找 Google 代码 ID"
    url: "https://support.google.com/analytics/answer/9539598?hl=zh-Hans"
---

# 网站与应用数据流及衡量 ID

**管理 → 数据收集和修改 → 数据流 → 添加数据流**

1. 先选媒体资源。已有网站就打开**网站**对应行，从数据流详情复制**衡量 ID**。数字形式的数据流 ID 和媒体资源 ID 都不能代替 `G-XXXXXXXXXX`。

2. 新增时选**网站**，选好协议后填写不带协议的网站网址，为数据流命名并检查**增强型衡量功能**。

3. 点击**创建数据流 → 查看代码说明**。可沿用已有代码或安装一次。内容管理系统集成与手动代码并用可能重复统计浏览量。

![网站 → G-XXXXXXXXXX → Google 代码 · iOS → 软件包 ID → Firebase SDK · Android → 软件包名称 → Firebase SDK](./assets/data-streams.svg)

4. 选择 **iOS 应用**时填写软件包 ID，选择 **Android 应用**时填写软件包名称。点击**注册应用**，下载配置文件并按指引集成 Firebase SDK。

5. 两个应用平台分别建流。在**报告 → 实时概览**中按数据流名称创建比较，定位发送事件的安装实例。
