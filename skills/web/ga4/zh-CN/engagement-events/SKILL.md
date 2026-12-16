---
name: ga4-engagement-events
title: "事件频次与网页或屏幕浏览量"
description: "区分重复活动与覆盖人数，按网页路径定位互动。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["标准报告", "互动度", "事件 / 网页和屏幕"]
sources:
  - title: "“事件”报告"
    url: "https://support.google.com/analytics/answer/12926615?hl=zh-Hans"
  - title: "[GA4]“网页和屏幕”报告"
    url: "https://support.google.com/analytics/answer/12926732?hl=zh-Hans"
---

# 事件频次与网页或屏幕浏览量

**报告 → 互动度 → 事件 / 网页和屏幕**

1. 打开**事件**，按**事件名称**搜索准确标识符如 `file_download`。点击对应行查看该事件的详情卡片。

2. 对照**事件数**和**用户总数**。四位用户产生六次事件说明存在重复触发。若有关键事件列，可在菜单中指定事件。

3. 要查看内容，打开**网页和屏幕**，将首列从标题切换到**网页路径和屏幕类**，分开同名网页。

![事件名称 → file_download → 6 次事件 · 用户总数 → 不重复访客 → 4 位用户 · 网页路径 → /docs → 限定范围](./assets/engagement-events.svg)

4. 用 **+ 添加过滤条件**限定路径，在**事件数**下拉菜单选目标事件。结果反映限定内容上的互动次数。

5. **浏览量**包括一次访问中任意位置的重复浏览。只看每次会话的首个网页时用**着陆页**。新事件可能隔天才出现。
