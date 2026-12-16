---
name: macos-shortcuts-dictionary-paths
title: "嵌套键与设定词典值"
description: "按点分隔的键路径读取数据，再把修改后的子词典写回父词典。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["获取词典值", "设定词典值", "点表示法"]
sources:
  - title: "“获取词典值”操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdf01294032/7.0/mac/26"
  - title: "处理列表 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd9ba41d21b/7.0/mac/26"
  - title: "词典 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd43b69f337/7.0/mac/26"
---

# 嵌套键与设定词典值

按点分隔的键路径读取数据，再把修改后的子词典写回父词典。

1. 在词典后添加**获取词典值**。选**值**并输入 `address.geo.lat`，逐层访问三个命名字段。

2. 切换到**所有键**检查当前层的拼写和大小写。**所有值**只返回该层的值。

3. 若字段包含数组，先取出数组。用**从列表中获取项目**或**重复每一项**选取对象，再读取对象的键。

![获取词典值 — address.geo → 设定词典值 — lat → 31 → 逐层写回父词典 — geo → address](./assets/diagram.svg)

4. 要修改嵌套字段，先取出 `address.geo`，再用**设定词典值**指定键 `lat`、新数字及该子词典。

5. 将返回的词典作为 `address` 中新的 `geo`，再替换根词典中的 `address`。读取最后一个操作的结果即可看到更改。
