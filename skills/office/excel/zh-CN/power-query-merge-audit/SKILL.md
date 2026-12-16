---
name: excel-power-query-merge-audit
title: "Power Query：左外部联接与左反联接"
description: "按单键或复合键匹配，展开嵌套表，区分未匹配记录与已匹配的空字段。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [Power Query, 合并查询, 左外部, 左反, 对账]
sources:
  - title: "合并查询 (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/merge-queries-power-query"
  - title: "在 Excel for Mac 中导入和形状数据 (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/import-and-shape-data-in-excel-for-mac-power-query"
---

# Power Query：左外部联接与左反联接

**左外部** 保留左表全部行，**左反** 只保留未匹配的左表行。在 Power Query 编辑器中选用左表和右表两个查询，右侧键唯一时展开不会增加行数。

1. 在两个查询中将 **键** 设为 `转换 > 数据类型 > 文本`，放在任何转数字的步骤之前。用 `转换 > 格式 > 修整` 去掉首尾空格。

2. 选左表，点 `开始 > 合并查询 ▾ > 将查询合并为新查询`，下方选右表。两边都点 **键**。使用复合键时，两边再按住 Cmd（Windows 用 Ctrl）点 **组别**，确保选列顺序相同。
3. **联接种类** 选 **左外部**，确定后点右表列头的双箭头。只展开 **值**，取消 **使用原始列名作为前缀**。

![按相同顺序选择左右键列](./assets/joins.svg)

4. 若展开后行数增加，检查右侧键是否重复。右表字段为空和键不存在都可能产生 `null`。

5. 从原左表查询再次合并，改选 **左反**。删除嵌套表列，选 `开始 > 关闭并上载`，只留下右表中不存在的键。

![字段为空与键未匹配的区别](./assets/power-query-merge-audit.svg)
