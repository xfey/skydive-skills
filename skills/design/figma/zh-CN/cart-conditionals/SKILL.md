---
name: figma-cart-conditionals
title: "用原型变量和条件判断制作购物车步进器"
description: "用同一数值驱动数量与角标，限制最小值为零，并按实时件数分流结算页面。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [原型变量, 条件判断, 表达式, 购物车, 步进器, Set variable]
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

# 用原型变量和条件判断制作购物车步进器

商品行和购物车角标共用一个数字变量。原型变量和条件判断需要支持该功能的方案，例如 Professional 或 Education。

1. 打开 `Variables > + Create variable > Number`，命名为 **qty**，初始值设 **0**。选中数量文字，用 `Text > Apply variable > qty` 绑定。角标文字也绑定同一个变量。
2. 若加号和底板分层，先选中两层，按 **Cmd+K**（Windows **Ctrl+K**）在快捷操作中搜 `Frame selection` 包成画框。选整个加号按钮，点 `Prototype > Interactions > +`。选 `On click > Set variable`，目标 **Target** 选 **qty**，值 **Value** 填 `qty + 1`。编辑表达式时从候选列表选变量。

![一个数值变量同时更新商品数量和购物车角标](./assets/binding.svg)

3. 减号按钮选 `On click > Conditional`。在 **If** 填 `qty > 0`，在该分支内添加 `Set variable`，目标 **Target** 为 **qty**，值 **Value** 为 `qty - 1`。**Else** 留空。动作若放在分支外，数量为零时仍会执行。
4. 准备 **Review**（订单确认）和 **Empty**（空购物车）两个目标画框。结算按钮添加 `On click > Conditional`，满足 `qty > 0` 时选 `Navigate to > Review`，**Else** 选 `Navigate to > Empty`。
5. 选中购物车，按 **Option+Cmd+Return**（Windows **Ctrl+Alt+Enter**）演示。从零依次点 **−、+、+、−**，两处数字应同步显示 **0、1、2、1**。

![减号和结算使用同一判断条件，分别控制数值更新与页面跳转](./assets/branches.svg)
