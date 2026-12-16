---
name: macos-shortcuts-filter-files
title: "按元数据过滤文件、排序并限制数量"
description: "缩小已有文件列表的范围，保留最新或最大的匹配项。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["过滤文件", "添加过滤条件", "排序方式", "限制"]
sources:
  - title: "“查找”和“过滤”操作介绍 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd3c845e881/7.0/mac/26"
  - title: "添加过滤参数 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdbdab3433f/7.0/mac/26"
---

# 按元数据过滤文件、排序并限制数量

缩小已有文件列表的范围，保留最新或最大的匹配项。

1. 将**过滤文件**放在**获取文件夹内容**后，或将输入指定为“访达”选区。查询范围由传入的集合决定。

2. 点按**添加过滤条件**并逐段修改该行。选**文件扩展名**和相等条件，输入不带点的 `pdf`。

3. 添加第二个条件后会出现**全部**和**任一**。匹配多个候选扩展名用**任一**，同时限定扩展名和文件大小用**全部**。

![添加过滤条件 — 扩展名 = pdf → 排序方式 — 修改日期降序 → 限制 — 前 3 项](./assets/diagram.svg)

4. 将**排序方式**设为修改日期，在**顺序**中选最新优先。按大小排列时改选文件大小，按需调整顺序。

5. 启用**限制**，设定排序后保留的最大项目数。按住 Control 键点按数量箭头，即可用变量代替固定数字。
