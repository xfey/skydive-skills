---
name: gws-variable-chips
title: "变量条状标签与同步文本"
description: "在同一文档复用变量值，修改一次即可更新所有关联位置。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Google 文档", "变量条状标签", "变量"]
sources:
  - title: "插入和使用变量条状标签"
    url: "https://support.google.com/docs/answer/13584275?hl=zh-Hans"
---

# 变量条状标签与同步文本

**Google 文档 → 插入 → 智能条状标签 → 变量**

- 在支持此功能的工作或学校账号中打开“变量”，也可在 `@` 菜单搜索“变量”（`variable`）。选择“插入新变量”。

- 为变量起一个便于查找的名称。名称用于检索，值才是正文中显示的内容。

- 在标签中输入值。到另一个插入点输入 `@`，按名称搜索刚才的变量。

![修订号变量 → v2 → v3 · 关联标签 → v3 · v3 · v3 · 普通文本 → v2](./assets/diagram.svg)

- 每次选择已有变量。另建不同名称的变量会得到独立的值，即使显示的文本相同。

- 点击任一实例修改值。文档内引用该变量的条状标签一起更新，含有旧值的普通文本保持不变。

- 每行需要独立选择状态时用单独的下拉菜单。修订号等处处一致的内容可共用一个变量。
