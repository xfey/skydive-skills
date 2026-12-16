---
name: gws-attachment-search
title: "按附件、大小与邮件时长检索"
description: "按文件类型和滚动时间窗口查找邮件，并将搜索扩展至垃圾邮件和已删除邮件。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Gmail", "附件", "大小", "日期搜索"]
sources:
  - title: "在 Gmail 中优化搜索结果"
    url: "https://support.google.com/mail/answer/7190?hl=zh-Hans"
---

# 按附件、大小与邮件时长检索

**Gmail → 搜索邮件 → 显示搜索选项**

- 勾选“包含附件”，也可在主搜索框输入 `has:attachment`。用 `filename:pdf` 限定文件类型。

- `has:attachment {filename:pdf filename:xlsx}` 接受这两种扩展名。指定文件名用 `filename:"report.pdf"`。

- `larger:10M smaller:25M` 按整封邮件的大小筛选，包含编码开销和其他附件。

![newer_than:1y → 近一年 · older_than:30d → 排除近 30 天 · filename:pdf → 匹配 PDF](./assets/diagram.svg)

- `older_than:30d newer_than:1y` 限定在 30 天前至一年前之间。`d`、`m`、`y` 分别代表天、月、年。

- 固定区间可用 `after:2025/01/01 before:2025/02/01`。相对时间的边界随查询日期移动。

- 用 `in:anywhere filename:pdf larger:10M older_than:1y` 同时搜索“垃圾邮件”“已删除邮件”、归档邮件和收件箱。
