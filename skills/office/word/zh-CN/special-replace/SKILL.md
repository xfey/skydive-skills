---
name: word-special-replace
title: "特殊字符、剪贴板内容与查找的文字"
description: "区分段落、手动换行与嵌入式图形，替换时复用匹配内容或剪贴板。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["特殊格式", "段落标记", "手动换行符", "剪贴板", "全部替换"]
sources:
  - title: "查找和替换Word中的文本 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/training/find-and-replace-text-in-word"
  - title: "Finding and replacing characters using wildcards"
    url: "https://wordmvp.com/FAQs/General/UsingWildcards.htm"
---

# 特殊字符、剪贴板内容与查找的文字

**特殊格式**菜单随光标所在框和通配符模式变化。查找代码和替换代码的用途不同。

1. 打开`编辑 > 查找 > 高级查找和替换 > 替换`（Windows `Ctrl+H > 更多`）。展开选项，取消**使用通配符**，清除两个输入框中残留的格式条件。

2. 查找 `^l`（小写 L）替换为 `^p`，将手动换行转为分段。查找 `^p^p` 替换为 `^p`，可合并相邻的两个段落标记。

![关闭通配符后的查找与替换](./assets/special-replace.svg)

3. `^t` 代表制表符，`^g` 查找嵌入式图形。**替换为**中的 `^&` 代表本次匹配的全部内容，例如 `(^&)` 给每个匹配项加圆括号。

4. 先复制带格式文字或嵌入式图片，若能选**剪贴板内容**，用 `^c` 替换。开启通配符后用 `^13` 查找段落标记，替换端仍用 `^p` 插入。
