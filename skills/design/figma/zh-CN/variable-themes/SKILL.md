---
name: figma-variable-themes
title: "颜色变量别名与模式继承"
description: "用语义变量引用基础色，按图层层级解析显式模式与继承模式。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [变量, 设计令牌, 变量别名, 深色模式, 主题切换, Design Tokens]
sources:
  - title: "Create and manage variables and collections"
    url: "https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections"
  - title: "Modes for variables"
    url: "https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables"
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
---

# 颜色变量别名与模式继承

别名建立变量之间的引用关系，模式决定读取集合的哪一列。多列配置需方案支持多模式。

- 在 **Variables → + Create variable → Color** 创建基础色。用 **More options → Create collection** 单独建立语义集合，按背景、文字等用途命名变量。

- **New variable mode** 以首列数值初始化新列。可命名为 **Light** 和 **Dark**。最左列为默认模式。

- 右击语义变量的值，选 **Create alias**，按模式从 **Libraries** 选基础色。修改基础色会更新所有引用它的别名。

![同一语义变量在两种模式下引用不同基础色](./assets/aliases.svg)

- 用 **Fill → Apply styles and variables** 绑定语义色，选择方形变量色块。可在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Select matching layers** 批量绑定匹配层。

- **Appearance → Apply variable mode** 给画框指定集合模式。**Auto** 优先继承最近的显式祖先模式，再用页面模式或集合默认值。子层指定的模式会继续传给下级。

![相同绑定随父级模式解析为不同颜色](./assets/inheritance.svg)
