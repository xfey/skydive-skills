---
name: raycast-snippet-keywords
title: "控制片段关键词和展开时机"
description: "在输入框自动展开缩写，针对特定 App 停用自动展开。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Expansion Mode", "Create Snippet", "Keyword", "Disabled Applications", "剪贴与片段"]
sources:
  - title: "Snippets · Raycast Manual"
    url: "https://manual.raycast.com/snippets"
---

# 控制片段关键词和展开时机

在输入框自动展开缩写，针对特定 App 停用自动展开。

1. 运行 **Create Snippet**。在 **Snippet Text** 填入替换内容，用 **Name** 命名，**Keyword** 填较少误触的 `;;sig` 等短语。

2. 按 `⌘↩` 保存，在目标 App 输入关键词。若只想从 **Search Snippets** 手动调用，留空 **Keyword**。

3. 在 **Settings → Snippets** 打开 **Enable Snippet Expansion**。把 **Expansion Mode** 设为 **Immediately**，输入最后一个字符便展开。

![Immediately → 输入末字即替换 · Keeping → 展开后保留空格 · Discarding → 展开后去掉空格](./assets/diagram.svg)

4. **After Delimiter (keeping)** 等到空格或标点才展开，并保留该字符。**After Delimiter (discarding)** 会去掉触发展开的分隔符。

5. 在 **Disabled Applications → +** 添加 App，仅在这些 App 中停用自动替换，仍可手动粘贴。

6. 若展开时缺字，把 **Response Time** 调为 **Delayed** 或 **Extended**。所有关键词都不触发时，到 macOS「隐私与安全性 → 辅助功能」给 Raycast 授权。
