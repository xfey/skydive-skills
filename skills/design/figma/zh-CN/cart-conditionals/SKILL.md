---
name: figma-cart-conditionals
title: "原型变量与条件表达式（Set variable / If-Else）"
description: "让多层共享变量，用表达式更新数值，并通过 Conditional 分支控制动作执行。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [原型变量, 条件判断, 表达式, If Else, Set variable]
sources:
  - title: "Use variables in prototypes"
    url: "https://help.figma.com/hc/en-us/articles/14506587589399-Use-variables-in-prototypes"
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
  - title: "Use expressions in prototypes"
    url: "https://help.figma.com/hc/en-us/articles/15253194385943-Use-expressions-in-prototypes"
  - title: "Multiple actions and conditionals"
    url: "https://help.figma.com/hc/en-us/articles/15253220891799-Multiple-actions-and-conditionals"
---

# 原型变量与条件表达式（Set variable / If-Else）

绑定图层读取变量当前值。在支持高级原型的方案中，原型动作可在播放时更新变量。

- 在 **Variables → + Create variable → Number** 建立数值变量并设置初值。各显示层分别在 **Text → Apply variable** 绑定同一变量。

- 在 **Prototype → Interactions → +** 给选区添加触发器。若多层共用热区，先在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Frame selection** 包成画框。

- **On click → Set variable** 写入 **Target**。在 **Value** 中从候选项选变量并输入表达式，如 `n + 1`。结果类型须与目标一致。

![一次数值赋值同步更新两处文字绑定](./assets/binding.svg)

- **Conditional → If** 判断布尔表达式。若下限为零，把写入 `n - 1` 的 **Set variable** 放在 `n > 0` 分支内。**Else** 留空即可保持原值。

- **If / Else** 可各放一个 **Navigate to**，指定不同目标。条件外的动作不受判断结果控制。按 **Option+Cmd+Return**（Windows **Ctrl+Alt+Enter**）在 **Present** 中测试。

![同一条件可限制赋值，也可选择跳转目标](./assets/branches.svg)
