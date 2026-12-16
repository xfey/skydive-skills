---
name: gws-conditional-format
title: "自定义公式与整行条件格式"
description: "固定状态列，让行引用随行号变化，并处理规则冲突。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "条件格式", "自定义公式"]
sources:
  - title: "在 Google 表格中使用条件格式规则"
    url: "https://support.google.com/docs/answer/78413?hl=zh-Hans"
---

# 自定义公式与整行条件格式

**Google 表格 → 选择 A2:F100 → 格式 → 条件格式**

- 选择“单一颜色”，确认应用范围从 A2 开始，避开第 1 行标题。

- 在“符合以下条件时为单元格应用格式”下选“自定义公式为”。输入 `=$C2="Done"`，在“格式样式”中选择填充色，点“完成”。

- 以左上角单元格为基准写规则。`$C` 让 A 到 F 列都检查 C 列，`2` 会随行号变为 3、4 等。

![行 / 判断 / C / 填色范围 · 2 / $C2 / Done / A2:F2 · 3 / $C3 / Open / — · 4 / $C4 / Done / A4:F4](./assets/diagram.svg)

- `=$C$2="Done"` 会让所有行都取决于 C2。应用范围从第 5 行开始时，改用 `=$C5="Done"`。

- 若还要求 A 列非空，用 `=AND($A2<>"",$C2="Done")`。自定义规则跨工作表引用时用 `INDIRECT`。

- 在边栏拖动规则调整顺序。表格使用首条满足的规则，应将范围较窄的例外条件放在通用条件之前。
