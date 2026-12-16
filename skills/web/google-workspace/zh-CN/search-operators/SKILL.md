---
name: gws-search-operators
title: "Gmail 搜索运算符与条件分组"
description: "用地址、主题短语、排除项和多组备选条件缩小邮件范围。"
app: google-workspace
app_name: "Google Workspace"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["Gmail", "搜索运算符", "OR", "标签"]
sources:
  - title: "在 Gmail 中优化搜索结果"
    url: "https://support.google.com/mail/answer/7190?hl=zh-Hans"
---

# Gmail 搜索运算符与条件分组

**Gmail → 搜索邮件**

- `from:amy@example.com to:me` 要求两项同时满足。指定收件人时用 `to:team@example.com`。

- 加上 `subject:"weekly review"`，限定主题中连续出现该短语。省略字段名时正文也可能命中。

- `from:amy OR from:lee` 匹配任一发件人。`OR` 须大写，也可用英文花括号包住备选项。

![from:amy to:me → 同时满足 · {from:amy from:lee} → 任一发件人 · -label:done → 排除已标记项](./assets/diagram.svg)

- `{from:amy from:lee} label:review -label:done` 要求邮件带有 review 标签，并排除带 done 标签的邮件。

- 减号只排除紧跟其后的条件。写成 `-subject:"out of office"`，减号后不留空格。

- Gmail 先匹配单封邮件，再显示会话。若某封回复似乎违反排除条件，展开会话查找实际命中的邮件。
