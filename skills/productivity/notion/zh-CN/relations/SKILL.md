---
name: notion-relations
title: "关联方向、页面数量限制与显示方式"
description: "关联存储页面引用，方向决定在哪些位置可以编辑连接。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["关联", "双向关联", "属性可见性"]
sources:
  - title: "关系与汇总"
    url: "https://www.notion.com/zh-cn/help/relations-and-rollups"
  - title: "布局"
    url: "https://www.notion.com/zh-cn/help/layouts"
  - title: "Notion 更新日志 · 2022-08-25 · 数据库关联分区"
    url: "https://www.notion.com/zh-cn/releases/2022-08-25"
---

# 关联方向、页面数量限制与显示方式

关联存储页面引用，方向决定在哪些位置可以编辑连接。

1. 添加 `关联` 属性，选择目标数据库后点击 `添加关联`。不同数据库之间默认为单向关联。

2. 开启在目标数据库中显示的选项，命名反向属性即可双向编辑。自关联时选 `此数据库`，仅在需要区分两个角色时添加反向属性。

3. 选择 `1 page` 限制为一页，或用 `No limit` 取消数量限制。在单元格搜索并点击页面即可关联，减号只移除连接。

![单向关联 — A → B · 双向关联 — A ↔ B · 属性可见性 — 为空时隐藏](./assets/diagram.svg)

4. 在记录中选 `属性可见性 → 为空时隐藏`。在选页菜单的 `•••` 中把其他字段拖入 `在关联中显示`，即可随关联显示。

5. 在 `自定义布局` 的主页面点 `+` 添加独立关联模块。旧版若提供显示方式菜单，可在普通属性行、展开的页面分区与极简显示之间切换。
