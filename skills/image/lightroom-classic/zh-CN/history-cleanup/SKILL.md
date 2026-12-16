---
name: lightroom-classic-history-cleanup
title: "历史记录步骤清理与目录优化"
description: "历史记录清理可精简编辑步骤、保留当前外观，并按需保留导入和导出等里程碑。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["历史记录", "目录设置", "优化目录", "快照"]
sources:
  - title: "Photoshop Lightroom Classic 中的修改照片模块选项"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/develop-module-options.html"
  - title: "如何在 Lightroom Classic 中备份目录"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/manage-catalogs-and-files/back-catalog.html"
  - title: "What's New in Lightroom Classic 16.0, Mobile & Desktop (November 2026)? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/whats-new-in-lightroom-2026-11/"
---

# 历史记录步骤清理与目录优化

16.0 在**修改照片 > 历史记录**支持选择性清理。仍需调用的状态可先右键该步骤选**创建快照**。

1. 右键分界步骤，选**清除此步骤下方的历史记录**。保留该步及更新记录。清理只影响步骤列表，当前调整保持不变。
2. 在网格多选后用**照片 > 清除历史记录步骤**。只清除修改照片步骤会保留导入、打印等里程碑，清除除最后一步以外的所有记录则连同里程碑一起移除。

![历史记录 · 保留里程碑 · 优化目录](./assets/controls.svg)

3. 在 **Lightroom Classic > 目录设置**（Windows **编辑 > 目录设置**）打开**元数据 > 历史记录步骤清理**。指定周期，再按时间或保留条数限制清理。**从不**停用计划。
4. 手动误清后立即按 **Cmd+Z**（Windows **Ctrl+Z**）还原。确认需要精简时用**文件 > 优化目录**回收数据库空间。
