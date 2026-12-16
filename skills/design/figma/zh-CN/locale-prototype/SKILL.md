---
name: figma-locale-prototype
title: "原型字符串绑定与模式切换（Set variable mode）"
description: "通过独立语言集合批量切换文本，排查页面模式与局部覆盖的优先级。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [多语言, 字符串变量, 原型交互, 切换模式]
sources:
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
  - title: "Modes for variables"
    url: "https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables"
  - title: "Variable modes in prototypes"
    url: "https://help.figma.com/hc/en-us/articles/15253268379799-Variable-modes-in-prototypes"
  - title: "11 uses for variables beyond light and dark mode"
    url: "https://www.alicepackarddesign.com/blog/uses-for-variables-beyond-light-and-dark-mode"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 原型字符串绑定与模式切换（Set variable mode）

**Set variable mode** 修改当前原型页面中某个集合的模式，其他集合保持独立。

- 在 **Variables** 中单独建集合，每种文案用途建一个 **String** 变量。用 **New variable mode** 给各语言增加对应列。

- 逐个选文字层，用 **Text → Apply variable** 绑定。长文本可限宽并设 **Auto height**，单行自动布局标签则可用 **Hug contents**。需绑定同一变量的重复文字可用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Select matching layers** 一并选中。

- 选触发层，设 **Prototype → Interactions → + → On click → Set variable mode**。先选集合再选目标模式。反向操作指定另一模式。

![页面动作切换同一集合中所有继承模式的字符串](./assets/locale-prototype.svg)

- **Present** 中只有继承页面模式的图层会跟随切换。逐层检查文字及父级的 **Appearance → Apply variable mode**，将局部覆盖改回 **Auto**。

- 若表达式需要固定读取某个语言版本，在交互编辑器中点变量并从 **Modes** 明确指定该模式。
