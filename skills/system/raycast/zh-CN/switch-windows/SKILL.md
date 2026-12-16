---
name: raycast-switch-windows
title: "按标题切换窗口或显隐整个 App"
description: "用文稿标题定位同一 App 的不同窗口，或用快捷键显隐整个 App。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Switch Windows", "Window Title", "Toggle Visibility", "搜索计算"]
sources:
  - title: "Navigation · Raycast Manual"
    url: "https://manual.raycast.com/navigation"
  - title: "Applications · Raycast Manual"
    url: "https://manual.raycast.com/applications"
---

# 按标题切换窗口或显隐整个 App

用文稿标题定位同一 App 的不同窗口，或用快捷键显隐整个 App。

1. 运行 **Switch Windows**，输入 App 名称，集中查看它已打开的窗口。

2. 用部分文稿名或会话标题缩小范围。核对标题旁的 App 名称，再按 `↩` 将目标窗口置前。

3. 在结果上按 `⌘K`，可以直接最小化或关闭该窗口，无需先切换过去。

![Window title → 切换到一份文稿 · Toggle Visibility → 显示或隐藏整个 App · Always Show → 始终置前](./assets/diagram.svg)

4. 隐藏 App 会同时隐藏它的其他窗口。要保留另一份文稿在屏幕上，应选择针对单个窗口的操作。

5. 若要按键直接切换 App，打开 **Settings → Applications**，在对应行用 **Record Hotkey** 录制。

6. 把 **Hotkey Action** 设为 **Toggle Visibility**，再按一次会隐藏前台 App。选 **Always Show** 则始终将它置前。
