---
name: macos-shortcuts-regex-groups
title: "匹配文本与编号捕获组"
description: "保留匹配对象，供“从匹配的文本中获取组”读取捕获内容。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["匹配文本", "从匹配的文本中获取组", "正则表达式"]
sources:
  - title: "转换操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd1d9413cfb/7.0/mac/26"
  - title: "使用“重复”操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdc11deb2c1/7.0/mac/26"
  - title: "浏览操作列表 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdc33e4f4da/7.0/mac/26"
---

# 匹配文本与编号捕获组

保留匹配对象，供“从匹配的文本中获取组”读取捕获内容。

1. 搜索**匹配文本**。在模式栏输入 `([A-Z]+)-([0-9]+)`，两侧不加斜杠，并指定来源文本。

2. 启用区分大小写后，第一组只接受大写字母。每次命中会返回 `ID-042` 这样的完整匹配。

3. 添加**从匹配的文本中获取组**并直接指定匹配结果。先转为纯文本会丢失捕获信息。

![匹配文本 — ID-042 · 第 1 组 — ID · 第 2 组 — 042](./assets/diagram.svg)

4. 第 1 组得到 `ID`，第 2 组得到 `042`。若只需分组而不占用捕获编号，可用 `(?:…)`。

5. 多个匹配可用**重复每一项**，在循环内将**重复项目**交给取组操作。保留文本类型即可保留前导零。
