---
name: ga4-search-and-forms
title: "网站搜索参数与表单互动"
description: "识别自定义查询键，区分开始填表、提交和成功受理。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据收集", "增强型衡量功能", "设置", "view_search_results", "form_submit"]
sources:
  - title: "增强型衡量事件"
    url: "https://support.google.com/analytics/answer/9216061?hl=zh-Hans"
  - title: "创建事件级范围的自定义维度"
    url: "https://support.google.com/analytics/answer/14239696?hl=zh-Hans"
---

# 网站搜索参数与表单互动

**管理 → 数据收集和修改 → 数据流 → 网站 → 选择数据流 → 增强型衡量功能 → 设置 ⚙**

1. 展开**网站搜索 → 显示高级设置**。将结果页网址与默认查询键 `q,s,search,query,keyword` 对照。

2. 若网址中有 `?term=boots`，在搜索字词查询参数中用英文逗号追加 `term`。省略问号、等号和值，保存设置。

3. 附加查询参数如 `category` 会生成 `q_category`。在**调试视图**检查 `view_search_results → search_term`。网址没有查询字符串时需另行埋点。

![?term=boots → 查询键    term → search_term = boots · 首次互动 → form_start → form_id · 提交动作 → form_submit → form_destination](./assets/search-and-forms.svg)

4. 开启**表单互动**。比较会话中首次互动的 `form_start` 和提交时的 `form_submit`。提交后仍可能无法通过服务器验证。

5. 要按表单出报告，在**管理 → 数据显示 → 自定义设置 → 创建自定义维度**中以**事件**为范围注册 `form_id`。用明确的成功信号统计已受理的潜在客户。
