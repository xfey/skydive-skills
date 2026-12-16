---
name: affinity-designer-layer-queries
title: "按名称、类型、标记与锁定状态查询图层"
description: "保存查询规则，随文档变化选取、隔离或隐藏匹配图层。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["图层标记", "图层名称", "匹配图层", "状态", "正则表达式"]
sources:
  - title: "Affinity Designer 2 · 状态面板"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Panels/statesPanel.html"
  - title: "Affinity Designer 2 · 图层状态"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/layerStates.html"
  - title: "Affinity Designer 2 · 在 Affinity 中使用正则表达式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Extras/regex.html"
---

# 按名称、类型、标记与锁定状态查询图层

保存查询规则，随文档变化选取、隔离或隐藏匹配图层。

1. 在**窗口 > 状态**选择**范围**，单击**添加新查询**并命名。每次运行都会重新判断现有图层，新增的匹配项也能纳入。

2. 按需启用**图层标记**、**图层类型**、**图层名称**或**锁定状态**。启用的条件须同时满足，同一标记条件中的多个颜色满足其一即可。

![按名称、类型、标记与锁定状态查询图层 · 图层标记 · 图层名称 · 匹配图层](./assets/controls.svg)

3. **图层名称**默认匹配完整名称。勾选**正则表达式**并输入 `^Icon-` 匹配以该前缀开头的图层。按 **Return**（**Enter**）确认，切换为**不是**可排除匹配项。

4. 单击**选择**、**显示**或**隐藏**。启用**并显示/隐藏其他**后，显示匹配项也会隐藏范围内的非匹配项。关闭该选项可保留其他图层的显示状态。
