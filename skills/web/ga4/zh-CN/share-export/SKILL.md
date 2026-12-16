---
name: ga4-share-export
title: "报告链接、PDF、CSV 与 Google 表格"
description: "选择在线报告链接或静态副本，核对表格导出行数上限。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["报告工具", "共享此报告", "报告链接、PDF、CSV 与 Google 表格"]
sources:
  - title: "分享和导出报告"
    url: "https://support.google.com/analytics/answer/9317657?hl=zh-Hans"
---

# 报告链接、PDF、CSV 与 Google 表格

**报告 → 打开报告 → 共享此报告**

1. 至少具有查看者权限，先设好日期范围、主维度和过滤条件。点击报告右上角的共享图标。

2. 交互查看用**分享链接 → 复制链接**。接收人需要媒体资源访问权限，复制链接不会授予角色。

3. 固定版式选**下载文件 → 下载 PDF 文件**。后续事件处理完毕后，快照不会自动刷新。

![分享链接 → 需媒体资源权限 → 在线报告 · 下载 PDF → 图表与版式 → 快照 · CSV 或 Google 表格 → 表格数据 → 最多 10 万行](./assets/share-export.svg)

4. 需要表格行时在**下载文件**中选**下载 CSV 文件**或**导出至 Google 表格**。两者最多导出 10 万行。

5. 触及上限时先分成互不重叠的子集再导出。跨日期分段的用户总数不能直接相加，回访用户可能重复出现。
