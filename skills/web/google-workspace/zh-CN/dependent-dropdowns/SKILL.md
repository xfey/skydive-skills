---
name: gws-dependent-dropdowns
title: "用辅助范围制作联动下拉菜单"
description: "在辅助单元格中用 FILTER 与 UNIQUE 生成随上级选项变化的下级列表。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "联动下拉菜单", "FILTER"]
sources:
  - title: "在单元格内创建下拉列表"
    url: "https://support.google.com/docs/answer/186103?hl=zh-Hans"
  - title: "FILTER 函数"
    url: "https://support.google.com/docs/answer/3093197?hl=zh-Hans"
  - title: "UNIQUE 函数"
    url: "https://support.google.com/docs/answer/10522653?hl=zh-Hans"
---

# 用辅助范围制作联动下拉菜单

**Google 表格 → 数据 → 数据验证 → 添加规则 → 下拉菜单（来自某个范围）**

- 同一工作表中，D2:D100 填类别，E2:E100 填对应选项，每行一对。A2 和 B2 留给两个菜单。

- G2 输入 `=UNIQUE(FILTER(D2:D100,D2:D100<>""))`。给 A2 设置第一个下拉菜单，来源选 `G2:G100`。

- H2 输入 `=IFNA(UNIQUE(FILTER(E2:E100,D2:D100=A2,E2:E100<>"")),"")`。留空 H3:H100 供结果展开。

![A2 → 上级类别 · H2:H100 → 匹配选项 · B2 → 下级菜单](./assets/diagram.svg)

- 给 B2 添加第二条规则，在范围选择器中填 `H2:H100`。选择器需要的是范围，公式应写在 H2。

- 改动 A2 会刷新选项，B2 的旧值可能仍保留。清空后重新选择。若 B2 非空，可用 `COUNTIF(H2:H100,B2)` 检查它是否在列表内。

- 多行独立联动时，需分别设置辅助区域和下级规则。直接复制来源相同的 B2，所有菜单仍由 A2 控制。
