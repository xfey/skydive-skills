---
name: raycast-fallback-commands
title: "用后备命令接收未匹配的搜索词"
description: "把原搜索词传给搜索引擎、脚本或 Quick AI，省去二次输入。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Fallback Commands", "Manage Fallback Commands", "Add to Fallbacks", "启动器"]
sources:
  - title: "Settings · Raycast Manual"
    url: "https://manual.raycast.com/settings"
  - title: "Fallback Commands · Raycast Manual v1"
    url: "https://manual.raycast.com/v1/fallback-commands"
  - title: "Script Commands · Raycast Manual"
    url: "https://manual.raycast.com/script-commands"
---

# 用后备命令接收未匹配的搜索词

把原搜索词传给搜索引擎、脚本或 Quick AI，省去二次输入。

1. v2 打开 **Settings → Launcher → Fallback Commands**。Raycast v1 可运行 **Manage Fallback Commands**。

2. 在主搜索选中支持接收查询的命令，按 `⌘K`，选 **Add to Fallbacks**。只有符合条件的命令才显示此项。

3. 在设置里拖动手柄，把首选目标移到最上方。也可用 **Move Up in Fallbacks** 和 **Move Down in Fallbacks** 调序。

![No match → 保留原搜索词 · Move Up in Fallbacks → 调整首选目标 · ↩ → 传给选中的命令](./assets/diagram.svg)

4. 输入一段匹配不到普通结果的短语。按 `↩` 前看清当前选中的目标，尤其是 **Quick AI** 排首位时。

5. 若目标是 **Script Command**，首个参数须为文本，其余参数设为可选。Raycast 会将搜索词传给第一个参数。

6. 用 **Remove from Fallbacks** 将命令移出后备列表，仍可按名称正常搜索调用。
