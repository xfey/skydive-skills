---
name: wps-office-writer-typesetting
title: "排版助手与段落重排"
description: "区分多余空段、手动换行和误分段，按标记选择清理工具。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 文字", "文字排版", "空段", "手动换行", "自动折行"]
sources:
  - title: "巧用文字排版工具 快速排版-WPS学堂"
    url: "https://www.wps.cn/learning/course/detail/id/526.html"
  - title: "如何设置文档段落重排？"
    url: "https://help.wps.cn/c/docs-cjwt/2113567270157086721"
  - title: "WPS文字查找替换定位功能使用指南"
    url: "https://help.wps.cn/c/docs-bjyxz/2104742029543723010"
  - title: "The Word Typesetting function in WPS Writer"
    url: "https://www.wps.com/academy/the-word-typesetting-function-in-wps-writer/1862940/"
---

# 排版助手与段落重排

在文字中选中待整理的连续正文。用 `开始 > 文字排版` 打开排版工具，部分版本的重排入口为 `开始 > 排版 > 段落重排`。

1. 用 **开始 > 显示/隐藏标记** 查看段落标记。硬回车分段，`Shift+Return`（Windows `Shift+Enter`）插入的手动换行显示为弯箭头。自动折行没有标记。

2. 对空段用 `删除 > 删除空段`。仅在手动换行割裂连续文字时用 **删除换行符**，保留需要分行的地址或诗行。

![空段 · 手动换行 · 自动折行](./assets/writer-typesetting.svg)

3. 要精确控制，选 `开始 > 查找替换 > 替换`，把 `^p^p` 换成 `^p`。一次合并一对，连续多个空段可重复处理。

4. 只重排每行末尾误带回车的正文，避开标题和列表。合并英文行时保留单词之间的空格。
