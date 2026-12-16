---
name: power-bi-relationship-direction
title: "星型架构、基数与交叉筛选方向"
description: "确定唯一键并控制维度筛选向事实表的传播。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["星型架构", "关系", "基数", "交叉筛选方向"]
sources:
  - title: "在 Power BI Desktop 中创建和管理关系 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-create-and-manage-relationships"
  - title: "了解星型架构及其对 Power BI 的重要性 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/guidance/star-schema"
  - title: "在 Power BI Desktop 中使用建模视图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-modeling-view"
---

# 星型架构、基数与交叉筛选方向

先确定事实表每行代表什么。每个维度键标识一个成员，多条事实记录可引用同一个键。

1. 在**模型视图**将维度键拖到事实表外键上。双击关系线查看**基数**和**交叉筛选方向**。

2. 维度到事实用 `1:*` **单向**筛选。表顺序反过来显示为 `*:1`。两列类型应一致，维度键需唯一。

![各维度单向筛选事实表](./assets/controls.svg)

3. `1:1` 要求两侧值唯一，筛选为双向。`*:*` 允许两侧重复，属于受限关系。

4. 两个事实表共享键时，将去重后的维度分别关联到两表。用维度切片器即可同时筛选两表。

5. **双向**允许事实表反向筛选维度。启用前沿活动关系检查是否存在第二条路径，避免传播歧义。
