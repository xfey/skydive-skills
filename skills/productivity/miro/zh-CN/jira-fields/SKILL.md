---
name: miro-jira-fields
title: "表格与时间线的 Jira 字段映射"
description: "识别会回写 Jira 的字段，通过记录侧栏编辑自定义值。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["拖入卡片", "同步字段", "本地字段"]
sources:
  - title: "Jira cards in Tables and Timelines FAQ"
    url: "https://help.miro.com/hc/en-us/articles/33772179950482-Jira-cards-in-Tables-and-Timelines-FAQ"
  - title: "Tables"
    url: "https://help.miro.com/hc/en-us/articles/22760922335506-Tables"
---

# 表格与时间线的 Jira 字段映射

识别会回写 Jira 的字段，通过记录侧栏编辑自定义值。

1. 拖 Jira 卡片到表格或时间线。导入和编辑需要符合条件的商务版或企业版 Accelerate 权限。能使用普通 Jira 卡片并不代表可编辑同步记录。

2. 点单元格查看 Jira 标志。可联动的系统字段包括标题、描述、负责人和状态。Miro 的 `End date` 对应 Jira 的 `Due Date`。

3. 选表格顶部 `+ → Add Jira fields`，勾选自定义字段 → `Save`。没有 Jira 标志的字段只在 Miro 保存。

![拖入卡片 · 同步字段 · 本地字段](./assets/diagram.svg)

4. 表格可按自定义字段分组或筛选。自定义单元格在表内只读时，点记录打开侧栏，在侧栏修改。

5. 侧栏缺字段时，检查 Jira 编辑界面是否包含它。若有多个近似命名的日期或故事点字段，应核对 `Start date` 与 `Estimate` 的映射。
