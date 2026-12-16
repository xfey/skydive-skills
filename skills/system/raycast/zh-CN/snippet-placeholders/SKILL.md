---
name: raycast-snippet-placeholders
title: "在片段中插入动态值与输入参数"
description: "把日期、剪贴板、命名参数和插入点组合在同一个模板中。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Snippet Text", "Dynamic Placeholders", "Clipboard", "Cursor", "剪贴与片段"]
sources:
  - title: "Dynamic Placeholders · Raycast Manual"
    url: "https://manual.raycast.com/dynamic-placeholders"
  - title: "Snippets · Raycast Manual"
    url: "https://manual.raycast.com/snippets"
---

# 在片段中插入动态值与输入参数

把日期、剪贴板、命名参数和插入点组合在同一个模板中。

1. 在 **Create Snippet → Snippet Text** 输入 `{date} {time} — {clipboard}`。展开时会使用当时的日期、时间和最近复制的文本。

2. `{date format="yyyy-MM-dd" offset="+2d"}` 表示两天后的日期。在偏移量中，大写 `M` 为月，小写 `m` 为分钟。

3. `{cursor}` 只能放一次。例如 `({cursor})` 粘贴后，插入点停在括号内，可继续输入。

![{date} {time} → 展开时的日期与时间 · {clipboard} → 最近复制的文本 · ({cursor}) → 在括号内继续输入](./assets/diagram.svg)

4. 加入 `{argument name="topic"}`，从 **Search Snippets** 调用时填写。相同名字共用一次输入，最多可有三个不同参数。

5. 用 `{argument name="tone" default="neutral"}` 设置可选参数的默认值。`{clipboard | trim}` 去除首尾空白。

6. **AI Commands** 和 **Quicklinks** 可用 `{selection}` 读取选区。片段里要先复制选区，再用 `{clipboard}` 引用。
