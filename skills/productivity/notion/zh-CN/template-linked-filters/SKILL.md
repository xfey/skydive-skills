---
name: notion-template-linked-filters
title: "数据库模板内链接视图的自引用筛选"
description: "通过关联筛选让嵌入视图随新建父页面自动绑定。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["数据库模板", "关联数据源视图", "关联", "自引用筛选"]
sources:
  - title: "数据库模板"
    url: "https://www.notion.com/zh-cn/help/database-templates"
  - title: "数据源"
    url: "https://www.notion.com/zh-cn/help/data-sources-and-linked-databases"
  - title: "关系与汇总"
    url: "https://www.notion.com/zh-cn/help/relations-and-rollups"
  - title: "视图、筛选、排序和分组"
    url: "https://www.notion.com/zh-cn/help/views-filters-and-sorts"
---

# 数据库模板内链接视图的自引用筛选

通过关联筛选让嵌入视图随新建父页面自动绑定。

1. 在子数据库新增指向父数据库的 `关联`。筛选条件会检查子页面上的该属性。

2. 在父库的新建菜单创建并命名模板。正文输入 `/database`，选 `链接到现有数据源` 并指定子库。

3. 在链接视图打开 `筛选`，选择关联属性并使用包含条件。搜索并选取**模板自身**作为页面值。

![模板 — 关联包含模板 · 页面 A — 关联包含 A · 页面 B — 关联包含 B](./assets/diagram.svg)

4. 从模板新建父页面，复制出的视图会改为筛选该父页面。配置时若选择已有父页面，各份副本都会指向它。

5. 保留这个单一的正向筛选，在视图内新建子页会带入关联。直接在源库添加时需另行指定父项。
