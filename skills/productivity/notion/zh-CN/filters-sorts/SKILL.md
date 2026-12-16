---
name: notion-filters-sorts
title: "高级筛选分组与多级排序优先级"
description: "筛选决定哪些行入选，排序优先级决定同值行的先后。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["高级筛选", "AND", "OR", "排序"]
sources:
  - title: "视图、筛选、排序和分组"
    url: "https://www.notion.com/zh-cn/help/views-filters-and-sorts"
---

# 高级筛选分组与多级排序优先级

筛选决定哪些行入选，排序优先级决定同值行的先后。

1. 进入 `视图设置 → 筛选`，选择属性、比较方式和值。要保留已有条件，在该条件选 `••• → 添加到高级筛选`。

2. 从头配置时选 `筛选 → 添加高级筛选`。外层设为 `AND`，加入条件 A，再建一个包含 B 和 C 的 `OR` 子组。

3. `A AND (B OR C)` 必须满足 A。若将 C 移到最外层用 OR 连接，满足 C 就能绕过 A。最多嵌套三层。

![AND — 同时满足 · A — 日期非空 · B OR C — 状态满足其一](./assets/diagram.svg)

4. 在 `排序` 中按优先级添加属性。拖动 `⋮⋮` 将主排序移到次排序上方。选择类属性的选项顺序决定其排序次序。

5. 点击 `为所有人保存` 可共享筛选或排序。只需个人调整时不要选择此项。
