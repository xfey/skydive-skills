---
name: tableau-set-actions
title: "集动作与非对称下钻"
description: "只展开选中的父成员，指定连续选择与清除选择如何改变集。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["更改集值", "下钻", "选择"]
sources:
  - title: "Tableau · 集动作"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/actions_sets.htm"
  - title: "Tableau · 创建集"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/sortgroup_sets_create.htm"
  - title: "Tableau · 逻辑函数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/functions_functions_logical.htm"
---

# 集动作与非对称下钻

集动作将成员键写入集，计算字段可仅对这些键显示下级标签。

1. 基于 `[Parent]` 创建空集 `[Open]`。在**行**先放父维度，再放 `IF [Open] THEN [Child] ELSE '' END`，其中下级字段为文本。

2. 选择**仪表板 → 动作 → 添加动作 → 更改集值**。源工作表需包含父维度，目标选择该数据源中的集。

![选择 · 更改集值 · 下钻](./assets/controls.svg)

3. **选择**用于单击展开，**悬停**用于预览，**菜单**生成工具提示命令。**为集分配值**替换成员，**将值添加到集**累积成员，**从集中移除值**扣除成员。

4. 清除选择时，**保留集值**维持已展开的分支，**从集中移除所有值**全部收起，**将所有值添加到集**全部展开。
