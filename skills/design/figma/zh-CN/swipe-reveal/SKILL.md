---
name: figma-swipe-reveal
title: "用智能动画实现列表左滑露出操作按钮"
description: "利用同名图层、裁剪内容和拖拽触发器，让消息行滑开并露出固定的归档按钮。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [智能动画, 拖拽交互, 左滑操作, 裁剪内容, 微交互, Smart animate]
sources:
  - title: "Smart animate layers between frames"
    url: "https://help.figma.com/hc/en-us/articles/360039818874-Smart-animate-layers-between-frames"
  - title: "Prototype triggers"
    url: "https://help.figma.com/hc/en-us/articles/360040035834-Prototype-triggers"
  - title: "Play your prototypes"
    url: "https://help.figma.com/hc/en-us/articles/360040318013-Play-your-prototypes"
---

# 用智能动画实现列表左滑露出操作按钮

用两个页面画框表示收起和展开位置。归档按钮始终留在滑动面板下方。

1. 在 **Inbox** 内建一个 **360 × 72** 的普通画框 **Row**，勾选裁剪内容 `Clip content`。把 **72 × 72** 的归档按钮 **Archive** 放在 **X 288**。上方叠一个不透明的 **360 × 72** 画框 **Front**，设 **X 0**，发件人和主题放进 Front。已有内容可按 **Cmd+K**（Windows **Ctrl+K**）在快捷操作中搜 `Frame selection` 包成画框。
2. 按 **Cmd+D**（Windows **Ctrl+D**）复制 Inbox，副本改名为 **Revealed**。只把副本的 `Row > Front` 移到 **X −72**。Archive 保持 **X 288**，Front 仍嵌套在 Row 内。

![上层面板向左移一个按钮宽度，归档按钮留在原位](./assets/offset.svg)

3. 在 `Prototype` 中从原页的 **Front** 连接点拖到 **Revealed** 页面。选择 `On drag > Navigate to`，动画 **Smart animate**、缓动 **Ease out**、时长 **200 ms**。从副本的 Front 用相同参数连回 Inbox。
4. 点 `Present`。向左拖动消息行露出归档按钮，向右拖动收起。拖动距离控制进度，松手后的收尾由缓动和时长决定。
5. 若面板变成淡入淡出，在 `Prototype` 中悬停于 Front，另一页的 Front 应同步高亮。检查两侧的父层 **Row** 和子层是否同名同层级，两页中 Archive 都应排在 Front 下方。

![父子层路径匹配时产生位移，父层改名会导致匹配失败](./assets/matching.svg)
