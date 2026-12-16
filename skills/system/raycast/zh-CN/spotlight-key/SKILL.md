---
name: raycast-spotlight-key
title: "用 Spotlight 快捷键唤出 Raycast"
description: "把 ⌘Space 交给启动器，同时保留 Spotlight 的文件内容索引。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Raycast Hotkey", "Spotlight", "⌘Space", "Pop to Root Search", "启动器"]
sources:
  - title: "Settings · Raycast Manual"
    url: "https://manual.raycast.com/settings"
  - title: "Keyboard Shortcuts · Raycast Manual"
    url: "https://manual.raycast.com/keyboard-shortcuts"
---

# 用 Spotlight 快捷键唤出 Raycast

把 ⌘Space 交给启动器，同时保留 Spotlight 的文件内容索引。

1. 点菜单栏的 Raycast 图标，或试按 `⌥Space` 打开启动器。按 `⌘,` 进入 **Settings**。

2. 在 macOS「系统设置 → 键盘 → 键盘快捷键 → 聚焦」中取消勾选「显示聚焦搜索」或改用其他组合键。

3. 回到 Raycast 的 **Settings → General**，点 **Raycast Hotkey**，按一次 `⌘Space` 完成录制。

![Show Spotlight search → 释放 ⌘Space · General → 录制 ⌘Space · Pop to Root Search → 立即返回主搜索](./assets/diagram.svg)

4. 在其他 App 中轻按新快捷键即可打开或收起启动器。如果响应稍慢，检查 Siri 是否占用了同一组合键的长按操作。

5. 如果按键后切换了输入法，到「键盘快捷键 → 输入法」检查是否有重复绑定。

6. 在 **Settings → Launcher → Pop to Root Search** 选 **Immediately**，下次打开即回到主搜索。也可让上次的界面最多保留 180 秒。
