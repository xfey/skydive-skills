---
name: ga4-path-exploration
title: "从起点正向探索与从终点反向回溯"
description: "展开后续操作，或从结果反查此前步骤。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["探索", "路径探索", "重新开始", "终点"]
sources:
  - title: "路径探索"
    url: "https://support.google.com/analytics/answer/9317498?hl=zh-Hans"
---

# 从起点正向探索与从终点反向回溯

**探索 → 路径探索 → 重新开始**

1. 正向分析时从**节点类型**将**事件名称**拖到**起点**，选择 `session_start`。点击步骤 +1 的节点展开后续操作。

2. 反向分析时点右上角**重新开始**。起点留空，选**终点 → 事件名称 → purchase**。

3. 向左看紧邻的步骤 −1。点击其中一个前序节点，展开该分支的步骤 −2。将某列节点类型改为网页路径可看页面跳转。

![步骤 −2 → view_item → 较早的操作 · 步骤 −1 → begin_checkout → 前一事件 · 终点 → purchase → 向左展开](./assets/path-exploration.svg)

4. 再点节点可收起。**+ 更多**可将每步展开到最多 20 个节点。灰色末端无法展开。右键**排除节点**可仅作用于当前位置或所有路径。

5. 将**值**从事件数切换到用户总数，在节点内去重。同一用户可走过多个分支，因此分支人数相加可能大于父节点。
