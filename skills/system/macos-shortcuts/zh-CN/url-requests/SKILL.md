---
name: macos-shortcuts-url-requests
title: "获取 URL 内容的方法、标头与请求体"
description: "配置 GET 查询，或发送带类型的 JSON、表单字段及二进制文件。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["获取 URL 内容", "标头", "请求体", "JSON"]
sources:
  - title: "提出第一个 API 请求 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd58d46713f/7.0/mac/26"
  - title: "解析 JSON · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdde2dfe749/7.0/mac/26"
  - title: "“获取词典值”操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdf01294032/7.0/mac/26"
---

# 获取 URL 内容的方法、标头与请求体

配置 GET 查询，或发送带类型的 JSON、表单字段及二进制文件。

1. 添加 **URL** 并输入端点。GET 查询在 `?` 后添加键值对，用 `&` 分隔。分别对动态值进行 URL 编码。

2. 添加**获取 URL 内容**，展开**更多内容**并选取**方法**。在**标头**中添加名称和值，例如 `Accept` 和 `application/json`。

3. POST、PUT 和 PATCH 会显示**请求体**。选 **JSON** 并明确指定每个字段的类型，以保留数字类型。

![URL — ?page=2 → 获取 URL 内容 — GET 与标头 → 获取词典值 — items](./assets/diagram.svg)

4. 带名称的字段和文件部分用**表单**，直接发送所选文件的原始内容用**文件**。编码方式需与端点要求一致。

5. 用**快速查看**检查响应。JSON 对象用**获取词典值**读取，数组用**重复每一项**遍历。
