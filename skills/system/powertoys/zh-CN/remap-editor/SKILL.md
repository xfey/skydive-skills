---
name: powertoys-remap-editor
title: "在新版键盘管理器中配置单独轻按映射"
description: "让单独轻按与组合按键执行不同操作，并筛选已有映射。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["键盘管理器", "新建映射", "单独轻按"]
sources:
  - title: "键盘管理器 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/keyboard-manager"
  - title: "Resources.resw · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/keyboardmanager/KeyboardManagerEditorUI/Strings/en-US/Resources.resw"
  - title: "KeyboardManagerProperties.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/KeyboardManagerProperties.cs"
---

# 在新版键盘管理器中配置单独轻按映射

让单独轻按与组合按键执行不同操作，并筛选已有映射。

1. 在 **PowerToys 设置 > 键盘管理器** 启用新版编辑器。选择**打开编辑器**或按 **Win+Shift+Q**，再选**新建映射（New remapping）**。

2. 在**触发器（Trigger）**中录入单键，例如左 **Ctrl**。在**操作**中选择重映射到按键或快捷方式，输出设为 **Esc**。

3. 单键触发时选择 **Condition > Alone (tap)**，只在单独轻按源键时发送 Esc。选择 **Always** 则在组合中也替换该键。

![触发键 — 左 Ctrl → 单独轻按 — Esc → 组合使用 — Ctrl + C](./assets/diagram.svg)

4. 保存后用筛选映射功能按修饰键或应用缩小列表。**Global only** 只显示未指定目标应用的映射。

5. 编辑对应行可更改条件，移除该行可恢复正常行为。避免同时设置通用 Ctrl 映射与仅左 Ctrl 映射。
