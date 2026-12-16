---
name: notion-formula-progress
title: "限制进度范围与生成彩色状态标签"
description: "保留数字比例用于排序，另用公式生成展示文本。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["Formulas 2.0", "进度", "style()"]
sources:
  - title: "函数简介"
    url: "https://www.notion.com/zh-cn/help/formulas"
  - title: "函数语法和功能"
    url: "https://www.notion.com/zh-cn/help/formula-syntax"
  - title: "Notion 更新日志 · 2022-08-11 · 进度条、默认模板与 /mermaid"
    url: "https://www.notion.com/zh-cn/releases/2022-08-11"
---

# 限制进度范围与生成彩色状态标签

保留数字比例用于排序，另用公式生成展示文本。

1. 在 `编辑公式` 中引用数字属性 `完成量` 和 `总量`。公式命名为 `比例`，输入 `if(prop("总量") > 0, min(1, max(0, prop("完成量") / prop("总量"))), 0)`。

2. 总量非正时返回零。要用原生进度条或圆环，在 `比例 → 编辑属性` 选择样式。结果限定在 0 到 1 之间，除数设为 1。

3. 在另一公式中输入 `let(n, floor(prop("比例") * 10), repeat("█", n) + repeat("░", 10 - n))` 得到十格整数进度条。

![比例 — 0.6 · 10 格进度条 — 填充 6 格 · style() — 60% 为进行中](./assets/diagram.svg)

4. 要显示标签可用 `ifs(prop("比例") >= 1, style("完成", "b", "green_background"), prop("比例") > 0, style("进行中", "blue"), "待办")`。

5. `ifs()` 命中首个真条件即返回，因此先判断是否完成。`"b"` 表示粗体，颜色名加 `"_background"` 可改为背景色。
