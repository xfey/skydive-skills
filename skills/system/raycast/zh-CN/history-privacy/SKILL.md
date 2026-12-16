---
name: raycast-history-privacy
title: "排除敏感 App 并设置历史保留期"
description: "让指定 App 的新复制内容不再入库，并单独清理已有记录。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Clipboard History", "Disabled Applications", "Keep history for", "Delete Entry", "剪贴与片段"]
sources:
  - title: "Clipboard History · Raycast Manual"
    url: "https://manual.raycast.com/clipboard-history"
  - title: "Cloud Sync · Raycast Manual"
    url: "https://manual.raycast.com/cloud-sync"
---

# 排除敏感 App 并设置历史保留期

让指定 App 的新复制内容不再入库，并单独清理已有记录。

1. 按 `⌘,`，打开 **Clipboard History → Disabled Applications**。这里列出 Raycast 忽略剪贴板变更的来源 App。

2. 点 **+** 加入密码管理器。列表已包含 **Passwords** 和 **Keychain Access**。若通过浏览器复制，需留意实际来源 App。

3. 要移除已有内容，运行 **Clipboard History**，选中条目后按 `⌘X` 执行 **Delete Entry**。

![Disabled Applications → 忽略以后复制的内容 · Delete Entry → 删除一条已有记录 · Keep history for → 设置历史保留期限](./assets/diagram.svg)

4. 批量清理时用 `⌘K → Delete Entries…` 指定时间段。**Delete All Entries** 会清空整个历史。

5. 在 **Settings → Clipboard History → Keep history for** 选择 **1 Day** 到 **3 Months**。Pro 另有 **6 Months**、**1 Year** 和 **Unlimited**，需手动选择。

6. 历史记录保存在本机。开启 **Save Universal Clipboard Items Immediately** 后，其他 Apple 设备传来的复制内容在粘贴前就会入库。
