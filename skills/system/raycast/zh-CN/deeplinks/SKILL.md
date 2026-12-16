---
name: raycast-deeplinks
title: "从外部深层链接调用命令"
description: "复制命令网址供快捷指令、Obsidian 或浏览器调用，并按需预填搜索词。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Copy Deeplink", "Shortcuts", "Obsidian", "raycast://", "系统与扩展"]
sources:
  - title: "Search Bar · Raycast Manual"
    url: "https://manual.raycast.com/search-bar"
  - title: "Deeplinks · Raycast API"
    url: "https://developers.raycast.com/information/lifecycle/deeplinks"
  - title: "Deeplinks · Raycast Manual v1"
    url: "https://manual.raycast.com/v1/deeplinks"
---

# 从外部深层链接调用命令

复制命令网址供快捷指令、Obsidian 或浏览器调用，并按需预填搜索词。

1. 在 **Root Search** 找到已安装且启用的命令。选中命令本身，按 `⌘K`，选择 **Copy Deeplink**。

2. 格式为 `raycast://extensions/<owner>/<extension>/<command>`。商店扩展使用清单中的标识，可能与显示名称不同。

3. 内置 **My Schedule** 的地址为 `raycast://extensions/raycast/calendar/my-schedule`。将其粘贴到浏览器地址栏即可唤起 Raycast。

![raycast → 内置命令的所有者 · calendar → 扩展标识 · my-schedule → 命令标识](./assets/diagram.svg)

4. 在 macOS「快捷指令」中把「URL」操作的结果交给「打开 URL」。在 Obsidian 写 `[日程](raycast://extensions/raycast/calendar/my-schedule)`。

5. 带搜索框的命令可追加 `?fallbackText=design%20notes` 预填内容。若命令声明了命名参数，`arguments` 接受经 URL 编码的 JSON 对象。

6. 在 Raycast 确认要执行的命令。链接发往另一台 Mac 时，那台机器也需要安装并启用对应命令。
