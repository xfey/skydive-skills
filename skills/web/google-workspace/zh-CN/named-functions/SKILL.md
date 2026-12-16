---
name: gws-named-functions
title: "命名函数与导入定义"
description: "将可复用表达式封装为带参数的函数，再导入其他电子表格。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 表格", "命名函数", "导入"]
sources:
  - title: "创建和使用命名函数"
    url: "https://support.google.com/docs/answer/12504534?hl=zh-Hans"
---

# 命名函数与导入定义

**Google 表格 → 数据 → 命名函数 → 添加新函数**

- 也可右键点击含公式的单元格，选“查看更多单元格操作 → 定义命名函数”，直接使用已有表达式。

- “函数名称”填 `NET_AMOUNT`。依次添加参数占位符 `amount` 和 `rate`。

- 在“公式定义”中输入 `=amount*(1-rate)`。若不同调用需要不同输入，将固定单元格引用换为参数。

![金额 amount → 200 · 比例 rate → 10% · amount × (1 − rate) → 180](./assets/diagram.svg)

- 点“下一步”，添加说明与示例，注明 rate 是比例，再点“创建”。`=NET_AMOUNT(200,10%)` 返回 180。

- 在其他电子表格中点“数据 → 命名函数 → 导入函数”。选择源文件和所需函数，点“导入”。

- 导入会覆盖同名定义。将突出显示的依赖函数也一起导入。源定义日后发生变化时需重新导入。
