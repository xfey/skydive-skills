---
name: raycast-settings-backup
title: "加密导出设置与按类别恢复数据"
description: "创建可迁移的备份，按计划自动导出，或只恢复所需类别。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Export Settings & Data", "Import Settings & Data", "rayconfig", "Backup", "AI与数据"]
sources:
  - title: "Import & Export · Raycast Manual"
    url: "https://manual.raycast.com/import-export"
  - title: "Cloud Sync · Raycast Manual"
    url: "https://manual.raycast.com/cloud-sync"
---

# 加密导出设置与按类别恢复数据

创建可迁移的备份，按计划自动导出，或只恢复所需类别。

1. 运行 **Export Settings & Data** 保存 `.rayconfig`。设置至少八个字符的导出口令并妥善保留，导入时需要使用。

2. v2 备份包含 **Settings, Aliases & Hotkeys**、商店扩展、布局、剪贴板历史等数据。本地脚本文件需另行保留。

3. 若只需迁移一个库，**Export Snippets** 和 **Export Quicklinks** 生成未加密的 JSON 文件。

![.rayconfig → 加密的完整备份 · .json → 明文数据集 · Import Settings & Data → 按类别导入](./assets/diagram.svg)

4. Pro 用户可在 **Settings → Advanced → Export** 设置计划备份。选 **Daily**、**Weekly** 或 **Monthly**，设置目录并保存有效口令。

5. 运行 **Import Settings & Data**，选择文件并输入口令，仅勾选需要恢复的类别。未勾选的类别保持原状。

6. **Restore Automatic Backup** 会覆盖所选数据。**Import AI chats as copies** 会替换账户中的对话和文件夹，同步设备也会受影响。
