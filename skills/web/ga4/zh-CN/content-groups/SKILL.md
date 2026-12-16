---
name: ga4-content-groups
title: "网页和屏幕报告中的内容组"
description: "通过内置 content_group 参数按栏目汇总网址。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["标准报告", "网页和屏幕", "内容分组", "content_group"]
sources:
  - title: "创建内容组"
    url: "https://support.google.com/analytics/answer/11523339?hl=zh-Hans"
  - title: "[GA4]“网页和屏幕”报告"
    url: "https://support.google.com/analytics/answer/12926732?hl=zh-Hans"
---

# 网页和屏幕报告中的内容组

**报告 → 互动度 → 网页和屏幕 → 内容分组**

1. 打开首列下拉菜单选择**内容分组**。此维度读取 `content_group` 参数，报告内无法通过网址规则为它赋值。

2. 网站需在网页浏览事件触发前为 Google 代码设置该参数。内置维度无需另行注册。

3. 在 Google 跟踪代码管理器中使用**变量 → 新建 → 正则表达式表格**，输入选**网页路径**。将 `^/docs/.*` 映射为固定栏目名并设置默认值。

![/docs/a → content_group → 文档 · /docs/b → content_group → 文档 · /news/a → content_group → 新闻](./assets/content-groups.svg)

4. 将变量作为代码的 `content_group` 值。预览两个网址，在**调试视图 → page_view** 中核对栏目名再发布。

5. 回到报告，点 **+** 添加网页路径。出现“未设置”时，检查缺失参数、未命中的路径以及代码是否执行过晚。
