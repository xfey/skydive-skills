---
name: raycast-root-search
title: "调整主搜索范围与收藏顺序"
description: "分别控制搜索来源、匹配宽松程度以及空搜索框下的收藏顺序。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Root Search", "Favorites", "Search Scopes", "Reset Ranking", "启动器"]
sources:
  - title: "Settings · Raycast Manual"
    url: "https://manual.raycast.com/settings"
  - title: "Search Bar · Raycast Manual"
    url: "https://manual.raycast.com/search-bar"
  - title: "Applications · Raycast Manual"
    url: "https://manual.raycast.com/applications"
---

# 调整主搜索范围与收藏顺序

分别控制搜索来源、匹配宽松程度以及空搜索框下的收藏顺序。

1. 打开 **Settings → Launcher → Customize Search**，分别开关 **Files** 和 **Contacts**，决定主搜索是否列出文件与联系人。

2. 在 **Root Search Sensitivity** 中，**High** 只保留较接近的结果。短词搜不到时可选 **Low** 放宽匹配。

3. 找不到 App 时，去 **Settings → Applications → Search Scopes**，用 **+** 加入目录，打开 **Deep Search** 最多向下查找三层。

![Customize Search → 文件与联系人 · High → 结果更少，匹配更准 · Add to Favorites → 输入前即可看到](./assets/diagram.svg)

4. 选中结果，按 `⌘K` 选择 **Add to Favorites**。清空搜索词后，收藏项会排在其他结果上方。

5. 在收藏项上用 **Move Favorite Up** 或 **Move Favorite Down** 调序。**Remove from Favorites** 恢复常规排名。

6. 如果某条命令总因使用频率排得太靠前，在它的操作面板选 **Reset Ranking** 即可单独重置。
