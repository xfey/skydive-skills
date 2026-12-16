---
name: github-web-issue-filters
title: "议题搜索与分类筛选"
description: "查找未排期议题，排除指定标签，并筛出已关联拉取请求的议题。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["议题讨论", "Issues", "assignee:", "label:", "linked:pr"]
sources:
  - title: "GitHub Docs · 筛选和搜索议题以及拉取请求"
    url: "https://docs.github.com/zh/issues/tracking-your-work-with-issues/using-issues/filtering-and-searching-issues-and-pull-requests"
  - title: "GitHub Docs · 搜索问题和拉取请求"
    url: "https://docs.github.com/zh/search-github/searching-on-github/searching-issues-and-pull-requests"
---

# 议题搜索与分类筛选

1. 打开 **Issues**（`g i`），将筛选条件换成 `is:issue is:open`。全站搜索时加 `repo:OWNER/REPO` 并选 **Issues**。

2. `author:@me` 查自己创建的议题，`assignee:@me` 查分配给自己的议题。查他人时换成不带 @ 的用户名。

3. 用 `label:bug -label:duplicate` 排除重复项。带空格的标签写成 `label:"help wanted"`。

![is:issue is:open → 开放议题 · label:bug -label:duplicate → 排除重复项 · no:milestone linked:pr → 未排期且已关联拉取请求](./assets/issue-filters.svg)

4. `no:milestone` 查未设里程碑的议题，`no:assignee` 查未分配的议题。叠加不同条件可缩小范围。

5. `linked:pr` 保留关联了可关闭该议题的拉取请求的结果，`-linked:pr` 则相反。仅提及编号未必建立这种关联。

6. 加 `sort:updated-asc` 将最久未更新的议题排在前面。复制结果网址可分享动态查询。
