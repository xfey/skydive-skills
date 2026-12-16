---
name: notion-offline-pages
title: "桌面端离线页面、数据库限制与同步"
description: "离线下载按设备保存。桌面和移动应用支持离线，网页版需要网络连接。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["可离线使用", "首个视图", "重新联网"]
sources:
  - title: "离线使用页面"
    url: "https://www.notion.com/zh-cn/help/use-pages-offline"
---

# 桌面端离线页面、数据库限制与同步

离线下载按设备保存。桌面和移动应用支持离线，网页版需要网络连接。

1. 桌面端联网时打开页面 → `••• → 可离线使用`。每台设备需分别开启。

2. 逐页下载需要的子页面。下载父页面不会递归包含所有子页面。

3. 下载数据库时会包含首个视图的前 50 行。超出范围的记录可单独下载对应页面。

![可离线使用 — 本机保存 · 首个视图 — 前 50 行 · 重新联网 — 同步变更](./assets/diagram.svg)

4. 在 `设置 → 离线` 查找或移除下载。付费方案还会缓存最近访问和收藏的页面，可关闭 `自动下载`。

5. 通过 `/` 菜单查看可离线使用的区块。重新联网会同步编辑。同一单选字段如有冲突，最终只能保留一个值。
