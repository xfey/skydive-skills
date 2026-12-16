---
name: wps-office-writer-wildcards
title: "通配符查找与格式替换"
description: "匹配不定长文本，分别指定查找内容与替换结果的格式。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 文字", "使用通配符", "单个字符", "多个字符", "格式"]
sources:
  - title: "WPS文字查找替换定位功能使用指南"
    url: "https://help.wps.cn/c/docs-bjyxz/2104742029543723010"
  - title: "Guide to Using the Find, Replace, and Go To Features in WPS Docs for Mac"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2103063649043730434-guide-to-using-the-find-replace-and-go-to-features-in-wps-docs-for-mac"
---

# 通配符查找与格式替换

在文字中选 `开始 > 查找替换 > 替换`，展开 **高级搜索** 并勾选 **使用通配符**。若 macOS 截获 `⌘H`，改用功能区（Windows `Ctrl+H`）。

1. 点入 **查找内容**，从 **特殊格式** 插入模式。`^#` 匹配数字，`?` 代表任意单个字符。`A?B` 匹配 A7B，会跳过 A27B。

2. 星号 `*` 匹配不定数量的字符。两侧写入固定文字，用 **下一处** 逐个观察实际匹配范围。

![单个字符 · 多个字符 · 格式](./assets/writer-wildcards.svg)

3. 只改格式时关闭通配符，清空两栏文字。光标放在 **查找内容**，点 **格式** 指定原属性，如倾斜。

4. 光标移至 **替换为**，再点 **格式** 指定目标属性。先替换一处再 **全部替换**。改查普通文字前清掉两栏的格式条件。
