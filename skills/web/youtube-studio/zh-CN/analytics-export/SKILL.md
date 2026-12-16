---
name: yt-studio-analytics-export
title: "内容分组与报告导出"
description: "复用一组上传内容，将当前细分报告导出为 CSV 或 Google 表格。"
app: youtube-studio
app_name: "YouTube Studio"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["分组", "CSV", "Google 表格"]
sources:
  - title: "YouTube 帮助 · 数据分析报告高级模式"
    url: "https://support.google.com/youtube/answer/9717005?hl=zh-Hans"
---

# 内容分组与报告导出

**数据分析 → 高级模式 → 频道选择器 → 分组**

- 打开**分组 → 创建新分组**。命名、选择视频并保存。数据分析分组只用于报表，不改变公开播放列表的顺序。

- 每组使用同一内容类型，最多 500 项。维护系列分组时需手动添加后续上传。

- 在选择器中选分组，打开比较控件添加另一组。比较总量前对齐统计日期和上线时长。

![分组 → 选定内容。报告 → 筛选与日期。导出 → CSV 或 Google 表格](./assets/diagram.svg)

- 设好细分维度、筛选条件和指标列。点击右上角**导出当前视图**导出该报告。

- 选择 **Google 表格**得到可编辑表格，或选**逗号分隔值 (.csv)** 做本地分析。导出结果是当时的数据快照。

- 工作室下载上限为 500 行。长报告可按日期或筛选范围拆分。同一人可能跨区间观看，不宜直接累加各段的唯一身份观看者人数。
