---
name: obsidian-property-types
title: "笔记属性类型与 YAML 元数据"
description: "设定全库统一的属性类型，填写日期与列表，在字段界面和源码之间切换。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["属性类型", "YAML", "复选框", "日期 & 时间"]
sources:
  - title: "Obsidian 帮助 · 属性"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E5%B1%9E%E6%80%A7.md"
  - title: "Obsidian 帮助 · 属性列表"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E5%B1%9E%E6%80%A7%E5%88%97%E8%A1%A8.md"
---

# 笔记属性类型与 YAML 元数据

属性编辑器将 YAML 写入笔记最开头两行 `---` 之间，每个键只能出现一次。

1. 按 `⌘;`（`Ctrl+;`）或选`更多选项 > 增加笔记属性`。填写属性名，点名称旁的类型图标。全库同名属性共用该类型。

2. **文本**存单个字符串，**列表**可有多项。YAML 内部链接需加引号，如 `"[[笔记]]"`。**数字**只填数值，不带单位。

![字段控件与对应的 YAML 值](./assets/property-types.svg)

3. **复选框**保存 `true` 或 `false`。**日期**写作 `YYYY-MM-DD`，**日期 & 时间**附加本地时间，如 `2026-01-02T09:30:00`。选择器遵循系统地区格式。

4. 在`设置 > 编辑器 > 笔记属性`选择**显示**、**隐藏**或**源码**。检查缩进或嵌套 YAML 时选择源码。
