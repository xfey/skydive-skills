---
name: github-web-iterations
title: "迭代时长、间隔与动态筛选"
description: "设置周期与间隔，让视图始终显示当前迭代。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["项目管理", "Projects v2", "Iteration", "Insert break", "@current"]
sources:
  - title: "GitHub Docs · 关于迭代字段"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/understanding-fields/about-iteration-fields"
  - title: "GitHub Docs · 筛选 项目"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects"
---

# 迭代时长、间隔与动态筛选

1. 在项目表格最右侧点 **+ → New field → Iteration**。以下筛选以字段名 `Iteration` 为例。

2. 设置 **Starts on** 和时长，单位选 **days** 或 **weeks**，点 **Save**。在单元格中选择所属周期。

3. 打开 **… → Settings → Iteration**。**Add iteration** 沿用现有时长，下拉菜单可另设起点和长度。

![1–14 日 → 迭代一 · 15–16 日 → 间隔 · 17–30 日 → 迭代二](./assets/iterations.svg)

4. 点周期日期选择新的起止日并 **Apply**。悬停在某次迭代上方的分隔线上可点 **Insert break**。

5. 检查后续日期后点 **Save changes**。间隔是迭代之间的空档，这些日期不属于任何迭代。

6. 用 `iteration:@current`、`iteration:@next` 或 `iteration:@previous` 筛选。相对周期会随时间变化，无需手动修改视图名。
