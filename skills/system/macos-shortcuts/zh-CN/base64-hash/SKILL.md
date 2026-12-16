---
name: macos-shortcuts-base64-hash
title: "Base64 编解码与文件哈希"
description: "区分原始字节和编码后的文本，选择正确的摘要输入。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["Base64 编码", "解码", "哈希", "SHA-256"]
sources:
  - title: "转换操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd1d9413cfb/7.0/mac/26"
  - title: "调整变量 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda36b9018b/7.0/mac/26"
  - title: "浏览操作列表 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdc33e4f4da/7.0/mac/26"
---

# Base64 编解码与文件哈希

区分原始字节和编码后的文本，选择正确的摘要输入。

1. 搜索 **Base64 编码**。选择文件记号会编码文件字节，选择文本记号则编码字符串本身。

2. 展开卡片，将**换行符**设为**无**，适合单个 JSON 字段。三个字母 `abc` 编码后为 `YWJj`。

3. 切换到**解码**可还原数据。解码数据 URL 前先移除 `data:image/png;base64,` 等前缀。

![Base64 编码 — abc → YWJj · 解码 — YWJj → abc · SHA-256 — ba7816bf…](./assets/diagram.svg)

4. 计算校验值时搜索**哈希**，选 **SHA-256** 并指定原始文件或解码后的字节。Base64 字符串会得到不同的摘要。

5. 用**如果**将十六进制文本与大小写一致的参考值比较。即使只多了末尾换行，摘要也会改变。
