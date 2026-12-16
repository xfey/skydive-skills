---
name: figma-truncate-titles
title: "文字截断、最大行数与文本框缩放"
description: "结合 Truncate text、限宽与自动高度，控制多行文字溢出与省略号。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [文字截断, 最大行数, 省略号, 自动布局]
sources:
  - title: "Explore text properties"
    url: "https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties"
  - title: "Adjust text dimensions and resizing"
    url: "https://help.figma.com/hc/en-us/articles/27378154668951-Adjust-text-dimensions-and-resizing"
---

# 文字截断、最大行数与文本框缩放

**Truncate text** 隐藏溢出内容并保留原文。**Max lines** 限制行数，短文本仍按实际行数占高。

- 普通画框内让文字换行时，限定文本宽度并选 **Auto height**。**Auto width** 会让行宽随内容延伸。

- 自动布局内，父框限宽，文字宽选 **Fill container**，高选 **Hug contents**。可按 **Shift+A** 或在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Add auto layout** 创建父框。

- 在 **Typography → Type settings** 开启 **Truncate text** 后再设 **Max lines**。固定高度时，截断位置由文本框边界决定。

![两行上限允许短文字只占一行，长文字超出后截断](./assets/truncate-titles.svg)

- 行高统一且无额外段间距时，最大文字高度为 **Max lines × 行高**。例如两行、行高 24 px，最多占 48 px。

- 用 **V** 调整父框宽度改变换行位置。省略号始终不出现时，检查中间画框是否随文字无限扩宽。
