---
name: indesign-grep-find-change
title: "GREP 查找与更改、捕获组和纯格式替换"
description: "重排捕获内容，用环视限定范围，改格式时保留原字符。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["查找/更改", "GREP", "捕获组", "后顾", "更改格式"]
sources:
  - title: "构建 GREP 表达式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/language-and-proofing/glyphs-characters-and-expressions/construct-a-grep-expression.html"
  - title: "查找并替换文本模式 (GREP)"
    url: "https://helpx.adobe.com/cn/indesign/desktop/language-and-proofing/glyphs-characters-and-expressions/find-and-replace-with-text-patterns-grep.html"
  - title: "查找和替换文本样式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/text-styles/find-and-replace-text-styles.html"
  - title: "保存和管理查找和替换问题"
    url: "https://helpx.adobe.com/cn/indesign/desktop/language-and-proofing/glyphs-characters-and-expressions/save-and-manage-find-and-replace-queries.html"
  - title: "用于查找和替换的搜索选项"
    url: "https://helpx.adobe.com/cn/indesign/desktop/get-started/settings-and-preferences/search-scope-options.html"
---

# GREP 查找与更改、捕获组和纯格式替换

查找与更改在指定范围内执行一次性编辑。搜索栏与替换栏的语法不同。

1. **范围**　按 `⌘F`（`Ctrl+F`）打开 `编辑 > 查找/更改 > GREP`。搜索范围选选定内容、文章（含溢流）或文档。主页和脚注可分别勾选。仅改文字前先清空查找格式和更改格式条件。

2. **捕获**　在**查找内容**输入 `(\d+)/(\d+)`，**更改为**输入 `$2–$1`。圆括号从左向右编号，`12/34` 变成 `34–12`。`$0` 代表整个匹配结果。

![捕获组 · 圆括号依次编号为 $1 和 $2 · 更改为 · 调换两组的顺序](./assets/grep-find-change.svg)

3. **边界**　`(?<=\[)\d+(?=\])` 匹配方括号内的数字。定长后顾与前瞻分别检查左右括号，括号不进入选区。

4. **只改格式**　按模式改格式时保留 `$0` 并设置**更改格式**。全局替换样式时可将两处文字栏留空，分别指定查找格式和更改格式。先查找下一个，再更改/查找或全部更改。常用条件可保存为查询。
