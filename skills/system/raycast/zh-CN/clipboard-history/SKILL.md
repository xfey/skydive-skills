---
name: raycast-clipboard-history
title: "筛选、固定与粘贴剪贴板记录"
description: "按类型找回复制过的内容，选择直接插入或重新放回剪贴板。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Clipboard History", "Pin Entry", "Copy to Clipboard", "⌘P", "剪贴与片段"]
sources:
  - title: "Clipboard History · Raycast Manual"
    url: "https://manual.raycast.com/clipboard-history"
  - title: "Action Panel · Raycast Manual"
    url: "https://manual.raycast.com/action-panel"
---

# 筛选、固定与粘贴剪贴板记录

按类型找回复制过的内容，选择直接插入或重新放回剪贴板。

1. 先把插入点放在目标输入框，再运行 **Clipboard History**。按名称或复制内容中的关键字查找。

2. 按 `⌘P`，按 **Text**、**Images**、**Files**、**Links**、**Emails** 或 **Colors** 筛选。一次复制的多个文件合在同一条记录里。

3. 按 `⌘E` 用 **Rename Entry** 添加便于检索的名称。常用内容可按 `⌘.` 执行 **Pin Entry**，再按取消固定。若要把条目做成模板，按 `⌘K` 选择 **Save as Snippet**。

![⌘P → 按内容类型筛选 · ↩ → 默认粘贴到当前 App · ⌘↩ → 默认复制以供稍后使用](./assets/diagram.svg)

4. 主要操作为 **Paste to Active App** 时，按 `↩` 会把所选条目粘贴到原来的插入点。

5. 按 `⌘↩` 执行 **Copy to Clipboard**。需要稍后再决定粘贴位置时，先复制，移到目标处再按 `⌘V`。

6. 若要对调默认行为，到 **Settings → Clipboard History** 展开该命令并修改 **Primary Action**。按 `⌘K` 查看当前按键分配。
