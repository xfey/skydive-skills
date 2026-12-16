---
name: word-wildcard-groups
title: "通配符分组、重复次数与替换顺序"
description: "用 Word 通配符捕获变长文字，按组号重新组合每个匹配项。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["使用通配符", "分组", "反向引用", "字符范围"]
sources:
  - title: "查找和替换Word中的文本 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/training/find-and-replace-text-in-word"
  - title: "Finding and replacing characters using wildcards"
    url: "https://wordmvp.com/FAQs/General/UsingWildcards.htm"
---

# 通配符分组、重复次数与替换顺序

**使用通配符**会改变**查找内容**中的标点含义。圆括号从左到右分组，组号从 1 起算。

1. Mac 用`编辑 > 查找 > 高级查找和替换`展开对话框（Windows `Ctrl+H > 更多`）。切换到**替换**并勾选**使用通配符**。

2. `[0-9]` 匹配一位数字，`[!0-9]` 匹配一个非数字字符。`{n,m}` 限定前一项重复次数，`@` 表示一次以上。字面问号写作 `\?`。

![替换为 \3/\2/\1 · 2026-12-08 → 08/12/2026](./assets/wildcard-groups.svg)

3. 查找 `([0-9]{4})-([0-9]{1,2})-([0-9]{1,2})`，**替换为**填 `\3/\2/\1`。第 1 组是年，第 3 组是日。

4. 用**查找下一处**看边界。模式两端可加 `<`、`>` 限制单词边界。例如 `2026-12-08` 变成 `08/12/2026`。此模式只检查位数。若系统列表分隔符为分号，可能要写 `{1;2}`。
