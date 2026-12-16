---
name: figma-responsive-card
title: "嵌套自动布局制作自适应卡片"
description: "用固定头像、填充容器的文案列和脱离排版的状态角标，让卡片随文字换行增高。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [自动布局, 填充容器, 适应内容, 绝对定位, 响应式卡片, Auto Layout]
sources:
  - title: "Guide to auto layout in Figma"
    url: "https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma"
  - title: "Create a responsive card with auto layout and constraints"
    url: "https://help.figma.com/hc/en-us/articles/18894664907287-Create-a-responsive-card-with-auto-layout-and-constraints"
  - title: "Figma高阶技能卡②丨掌握自动布局，你的设计生产效率才能指数级提升！ | 人人都是产品经理"
    url: "https://www.woshipm.com/share/6160518.html"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 嵌套自动布局制作自适应卡片

以宽 360 px 的个人资料卡为例。缩窄卡片时只压缩文案列，简介每多一行，底部操作区就往下移一行。

1. 选中姓名和简介，按 **Shift+A**（Windows **Shift+A**）添加自动布局，选 `Auto layout > Vertical`，间距 **Gap 4**，命名为 **Copy**。也可按 **Cmd+K**（Windows **Ctrl+K**）打开快捷操作，搜 `Add auto layout`。
2. 选中 **48 × 48** 的头像和 Copy，按 **Shift+A** 包成横排 **Row**，选 **Horizontal**、左上对齐、间距 **12**。再把 Row 和底部操作区包成纵排 **Card**，选 **Vertical**、间距 **12**、四边内边距 **16**。
3. Card 设固定宽 **Fixed width 360**，高度适应内容 **Hug contents**。从外到内将 Row、底部操作区、Copy 和两个文字层的宽度都设为填充容器 **Fill container**。Row 和 Copy 高度选 **Hug contents**，文字选自动高度 **Auto height**。

![卡片、横排和文案列的宽高规则](./assets/nesting.svg)

4. 将 **10 × 10** 的状态点放在 Row 内，与头像同级。点 `Ignore auto layout`（原绝对定位），在 `Position > Constraints` 选 **Left** 和 **Top**，设 **X 38、Y 38**。在图层面板里把状态点移到头像上方。
5. 把 Card 改为宽 **280**。扣掉两侧内边距 32、头像 48 和间距 12，文案列从 **268** 缩到 **188 px**。若文字仍然溢出，从 Row 向内逐层查找固定宽度。

![卡片缩窄后简介换行，状态点仍贴在头像右下角](./assets/reflow.svg)
