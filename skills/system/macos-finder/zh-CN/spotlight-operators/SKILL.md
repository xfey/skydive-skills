---
name: macos-finder-spotlight-operators
title: "聚焦关键词、短语与日期"
description: "在访达搜索栏中组合元数据字段、带引号的短语和布尔运算符。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["种类", "名称", "标签", "日期", "布尔运算"]
sources:
  - title: "在访达中缩小搜索结果范围 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mh15155/26/mac/26"
  - title: "在聚焦中缩小搜索结果范围 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchl4d69efd3/mac"
---

# 聚焦关键词、短语与日期

在访达搜索栏中组合元数据字段、带引号的短语和布尔运算符。

1. 在访达按 `⌘F`，选定范围，输入 `kind:pdf` 限定 PDF。也可试用本地化写法 `种类:pdf`。在其后加空格和搜索词进一步筛选。

2. 用 `name:"年度计划"` 在名称中查找完整短语。引号把词组作为整体。若要整个文件名相同，使用“名称”条件并选择“是”。

3. `tag:待审` 搜索标签。`kind:pdf AND tag:待审` 要求两者兼具。若关键词被当成普通文本，可从搜索栏建议中选择标签。

![kind:pdf → PDF 文件 · name:"年度计划" → 文件名包含短语 · NOT tag:草稿 → 排除草稿标签](./assets/diagram.svg)

4. 运算符用大写。`name:计划 OR name:提纲` 匹配任一，`kind:pdf NOT tag:草稿` 排除草稿。也可用减号排除词语，如 `计划 -草稿`。

5. 系统能识别 ISO 日期时，`date:>2025-01-01` 表示晚于该日。解析取决于地区。美式日期可用 `modified:>1/1/2025` 指定修改时间。

6. 若日期含义不明确，点按 **+** 选取“创建日期”或“上次修改日期”，再按本机显示的格式设置比较条件与日期。
