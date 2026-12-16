---
name: obsidian-nested-tags
title: "嵌套标签树与组合搜索"
description: "用斜杠组织层级标签，切换平铺与树状列表，点击组合筛选条件。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["标签列表", "显示嵌套情况", "tag:"]
sources:
  - title: "Obsidian 帮助 · 标签"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E6%A0%87%E7%AD%BE.md"
  - title: "Obsidian 帮助 · 标签视图"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%A0%87%E7%AD%BE%E8%A7%86%E5%9B%BE.md"
  - title: "Obsidian 帮助 · 搜索"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%90%9C%E7%B4%A2.md"
---

# 嵌套标签树与组合搜索

父标签搜索包含下级标签。即使没有单独使用父标签，斜杠也会建立层级。

1. 在正文输入 `#parent/child`，或在 `tags` 列表填 `parent/child`。标签不区分大小写，不能含空格，至少有一个非数字字符。

2. 在`设置 > 核心插件`启用**标签列表**与**搜索**。按 `⌘P`（`Ctrl+P`）执行**显示标签列表**，切换**显示嵌套情况**并用箭头展开分支。

![从父标签到子标签的搜索范围](./assets/nested-tags.svg)

3. 用**标签名称 (A-Z)**或**使用频次 (从高到低)**排序。计数表示含此标签的笔记数，点击标签发起 `tag:` 搜索。

4. 按住 `⌘`（`Ctrl`）点击其他标签，可将其加入或移出搜索条件。两个分支间用 `OR` 表示满足其一即可。
