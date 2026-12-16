---
name: notion-linked-views
title: "数据库链接视图与数据源切换"
description: "每个链接视图独立筛选、排序和分组，页面与属性定义仍归源数据库所有。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["关联数据源视图", "数据源", "筛选", "排序"]
sources:
  - title: "数据源"
    url: "https://www.notion.com/zh-cn/help/data-sources-and-linked-databases"
  - title: "视图、筛选、排序和分组"
    url: "https://www.notion.com/zh-cn/help/views-filters-and-sorts"
  - title: "共享和权限设置"
    url: "https://www.notion.com/zh-cn/help/sharing-and-permissions"
---

# 数据库链接视图与数据源切换

每个链接视图独立筛选、排序和分组，页面与属性定义仍归源数据库所有。

1. 输入 `/linked` 选 `关联数据源视图`，或输入 `/database` 选 `链接到现有数据源`。搜索数据源，复制已有视图或新建视图。

2. 在已有数据库打开滑杆菜单，选 `管理数据源 → 链接现有数据源`。`添加数据源` 则会新建一组页面。

3. 要保留原视图并切换数据集，可点视图旁的 `+`，为新视图选择另一数据源，再通过选项卡切换。

![源页面 — 共享修改 · 表格 — 按日期筛选 · 看板 — 按状态分组](./assets/diagram.svg)

4. 分别设置各视图的 `筛选` 与 `排序`。修改记录、属性或数据源标题会同步回源库。查看者需要源库访问权限。

5. 在 `管理数据源` 中点击链接来源旁的 `X` 可解除连接。对本地数据源使用 `移至垃圾箱` 则会影响底层数据。
