---
name: macos-finder-icloud-downloads
title: "iCloud 云盘的保留下载与移除下载"
description: "让指定文件始终保留下载以便离线使用，或移除本机副本来释放空间。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["iCloud 状态", "现在下载", "保留下载", "移除下载"]
sources:
  - title: "处理 iCloud 云盘中的文件夹和文件 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchl1a02d711/mac"
  - title: "查看 iCloud 云盘文件和文件夹状态 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlc994344b/mac"
---

# iCloud 云盘的保留下载与移除下载

让指定文件始终保留下载以便离线使用，或移除本机副本来释放空间。

1. 按 `⇧⌘I` 打开 iCloud 云盘。切到列表视图（`⌘2`），选取`显示 > 查看显示选项`（`⌘J`），勾选“iCloud 状态”。

2. “在 iCloud 中”表示仍需下载。联网时按住 Control 键点按项目，选择“现在下载”。等状态变成“已下载”再断网。

3. 启用“优化 Mac 储存空间”时，空间不足可能导致旧项目仅保留在云端。按住 Control 键点按文件或文件夹，选“保留下载”可让它常驻本机。

![现在下载 → 云端 + 本机 · 保留下载 → 云端 + 本机常驻 · 移除下载 → 仅云端](./assets/diagram.svg)

4. 再次选取“保留下载”取消勾选，允许系统日后优化。若要立即释放空间，对已同步的项目选取“移除下载”。

5. “正在等待上传”表示尚未存入云端。饼图表示传输进度。“空间不足”指 iCloud 容量不足，移除本机下载无法增加云端容量。

6. “移除下载”会在 iCloud 云盘保留项目供日后下载。移出 iCloud 云盘或移到废纸篓可能导致各设备上的云盘项目同步移除。
