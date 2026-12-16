---
name: raycast-cloud-sync
title: "选择云同步类别与查看同步进度"
description: "指定随账户同步的数据、仅留在本机的项目，以及同步停滞时的处理方式。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Cloud Sync", "Synced Content", "Synced Devices", "Pro", "AI与数据"]
sources:
  - title: "Cloud Sync · Raycast Manual"
    url: "https://manual.raycast.com/cloud-sync"
  - title: "Import & Export · Raycast Manual"
    url: "https://manual.raycast.com/import-export"
---

# 选择云同步类别与查看同步进度

指定随账户同步的数据、仅留在本机的项目，以及同步停滞时的处理方式。

1. 先用 **Export Settings & Data** 保存本地备份。在各设备的 **Settings → Account** 登录同一 Pro 账户。

2. 打开 **Settings → Cloud Sync → Sync Preferences**，选择 **Snippets**、**Quicklinks**、**Window Management Layouts** 等类别，开启右上角开关并确认。

3. 在 **Synced Devices** 查看已连接设备。进入 **Synced Content** 对比各类别的本地条数和云端总数，查看同步进度。

![Sync Preferences → 选择同步类别 · Synced Devices → 已连接设备 · Synced Content → 对照本地与云端条数](./assets/diagram.svg)

4. 同步过来的扩展需在各设备启用。即使相关设置已同步，凭据、密码、脚本文件和剪贴板历史仍只保存在本机。

5. 在 **Synced Content** 关闭单个类别可暂停该项。关闭整台设备的云同步会保留本地与云端副本，同时重置此设备的同步状态。

6. 进度停滞时，优先使用界面提供的 **Retry** 或重启 Raycast。关闭再开启同步会重新比对，可能覆盖本机修改。
