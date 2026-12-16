---
name: raycast-quicklink-targets
title: "指定 Quicklink 的打开方式"
description: "保存网页、本地目录或 App 链接，为单条快捷链接指定打开它的 App。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Create Quicklink", "Open With", "Prefer Existing Tabs", "常用工具"]
sources:
  - title: "Quicklinks · Raycast Manual"
    url: "https://manual.raycast.com/quicklinks"
  - title: "New in Raycast v2 · Raycast Manual"
    url: "https://manual.raycast.com/new-in-v2"
---

# 指定 Quicklink 的打开方式

保存网页、本地目录或 App 链接，为单条快捷链接指定打开它的 App。

1. 运行 **Create Quicklink**，在 **Link** 填入网址、`~/Documents` 等本机路径，或目标 App 支持的深层链接。

2. 在访达中先选中文件再调用命令，可自动填入路径。从浏览器自动取址时，macOS 可能会请求「自动化」权限。

3. 填写 **Name** 并选择 **Icon**。用 **Open With** 指定编辑器打开目录，或指定浏览器打开网站。

![Link → 网址或本地路径 · Open With → 指定打开方式 · Prefer Existing Tabs → 复用已有标签页](./assets/diagram.svg)

4. 添加 **Tags**，按 `⌘↩` 执行 **Save Quicklink**。在主搜索输入所取名称，按 `↩` 打开。

5. 在 **Search Quicklinks** 按 `⌘P` 按标签筛选。选中结果后用 `⌘K → Open With` 可临时改用其他 App 打开。

6. 在 **Settings → Quicklinks** 打开 **Prefer Existing Tabs**。支持的浏览器若已有相同网址，会直接切到该标签页。
