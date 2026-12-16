---
name: numbers-filter-rules
title: "全部、任一与可复用过滤规则"
description: "组合文本、数字和日期条件，临时停用全部过滤规则并保留设置。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["添加过滤条件", "添加规则", "全部", "任一"]
sources:
  - title: "在 Mac 上的 Numbers 表格中过滤数据 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan28bd63a8a/mac"
  - title: "在 Mac 上的 Numebrs 表格中按字母顺序或其他顺序排列表格数据 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tanb46cee2b1/mac"
  - title: "Mac 上 Numbers 表格的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tana45192591/mac"
---

# 全部、任一与可复用过滤规则

组合文本、数字和日期条件，临时停用全部过滤规则并保留设置。

1. 点按表格，打开`整理 > 过滤`并点按**添加过滤条件**。选取列、数据类型和条件，再输入比较值。

2. 前缀匹配可选取**开头为**等文本规则。数量使用数字界限，日历截止时间使用日期规则。

3. 用**添加规则**继续测试同一列，或用**添加过滤条件**选择另一列。新规则填写完成即生效。

![匹配项 → A · B → B · C · 全部 → B → 交集 · 任一 → A · B · C → 并集](./assets/diagram.svg)

4. 从顶部弹出式菜单选取**匹配所有过滤条件**或**匹配任意过滤条件**。区间上下界需同时成立，备选前缀则只需匹配一个。

5. 取消选择**过滤**可显示整表并保留规则。按 ⌥⌘F 可切换整组过滤条件。要永久移除某个条件，可单独删除该规则。
