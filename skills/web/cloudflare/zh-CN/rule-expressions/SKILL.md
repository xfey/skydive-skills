---
name: cloudflare-rule-expressions
title: "表达式生成器、集合与条件分组"
description: "组合主机名、路径及请求字段，避免误扩大匹配范围。"
app: cloudflare
app_name: "Cloudflare Dashboard"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["规则语言", "表达式生成器", "筛选器"]
sources:
  - title: "Cloudflare Docs · Edit expressions in the dashboard"
    url: "https://developers.cloudflare.com/ruleset-engine/rules-language/expressions/edit-expressions/"
  - title: "Cloudflare Docs · Phases list"
    url: "https://developers.cloudflare.com/ruleset-engine/reference/phases-list/"
---

# 表达式生成器、集合与条件分组

**域 → 规则 → 概述 → 创建规则 → 选择规则类型**

组合主机名、路径及请求字段，避免误扩大匹配范围。

- 先选规则类型。在“当传入请求匹配时”依次选字段、运算符和值。主机名等于 `example.com` 对应 `http.host eq "example.com"`。

- 在“编辑表达式”可输入 `http.host in {"example.com" "www.example.com"}`。集合项以空格分隔，字符串加引号，IP 和数字不用。

- 目录用 `starts_with(http.request.uri.path, "/docs/")`。路径不含查询字符串，需要时另匹配 `/docs`。

![a.example.com → HTTPS · ssl → 匹配 / b.example.com → HTTP · 非 TLS → 不匹配](./assets/diagram.svg)

- **and** 优先于 **or**。先给备选条件分组再加限制，如 `(http.host eq "a.example.com" or http.host eq "b.example.com") and ssl`。

- 部署前查看表达式预览。函数、嵌套分组和未列字段可能无法切回生成器，此时保留完整表达式并用编辑器修改。
