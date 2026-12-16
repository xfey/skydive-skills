---
name: macos-shortcuts-dictionary-json
title: "构建带类型的词典并解析 JSON"
description: "在 JSON 转换中保留数字、布尔值、数组和嵌套对象。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["词典", "JSON", "从输入中获取词典", "数组"]
sources:
  - title: "词典 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd43b69f337/7.0/mac/26"
  - title: "使用 JSON 介绍 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd0f2e057df/7.0/mac/26"
  - title: "解析 JSON · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdde2dfe749/7.0/mac/26"
---

# 构建带类型的词典并解析 JSON

在 JSON 转换中保留数字、布尔值、数组和嵌套对象。

1. 搜索**词典**，点按**添加新项目**并选取值类型。为每行指定不同的键。

2. 对 `2` 选**数字**，对真假值选**布尔值**。`"2"` 等文本值在 JSON 中会保留引号。

3. 为命名字段添加嵌套**词典**，为有序项目添加**数组**。展开该行以添加子项。

![词典 — count → 2 → 文本 — {"count":2} → 获取词典值 — count → 2](./assets/diagram.svg)

4. 将完成的词典插入**文本**即可获取 JSON。直接将词典传给另一操作可保留结构化访问能力。

5. 将 JSON 或属性列表文本传给**从输入中获取词典**。若 JSON 最外层是数组，先按列表处理各元素，再读取每项的键。
