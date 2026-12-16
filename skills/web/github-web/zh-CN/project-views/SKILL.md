---
name: github-web-project-views
title: "项目视图的分组、切片、排序与筛选"
description: "保存项目子集，区分视图调整与实际条目修改。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["项目管理", "Projects v2", "Group by", "Slice by", "Sort"]
sources:
  - title: "GitHub Docs · 自定义表格布局"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-table-layout"
  - title: "GitHub Docs · 筛选 项目"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects"
  - title: "GitHub Docs · 管理视图"
    url: "https://docs.github.com/zh/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/managing-your-views"
---

# 项目视图的分组、切片、排序与筛选

1. 在项目表格筛选栏输入 `assignee:@me status:"In progress"`。不同字段之间取交集。

2. 同一字段用逗号表示任选，如 `priority:P0,P1`。`no:priority` 选空值，`-status:Done` 排除已完成项。

3. **View → Group by** 将条目分区。拖到另一组会更新对应字段值。

![status:Todo,Done → 两种状态任选其一 · assignee:@me → 分配给我 · no:priority → 优先级为空](./assets/project-views.svg)

4. **View → Slice by** 在侧栏列出字段值。点某个值只缩小显示范围，不会改写条目。

5. 点 **View → Sort** 选字段并调整方向。**No sorting** 恢复手动顺序。

6. 用视图的 **Save changes** 发布配置。要保留原筛选条件时先复制视图。
