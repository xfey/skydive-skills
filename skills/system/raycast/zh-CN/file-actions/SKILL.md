---
name: raycast-file-actions
title: "预览文件、定位原件与复制路径"
description: "从文件名匹配结果查看元数据、快速查看内容或定位到访达中的原件。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Search Files", "Quick Look", "Show in Finder", "Copy Path", "搜索计算"]
sources:
  - title: "File Search · Raycast Manual"
    url: "https://manual.raycast.com/file-search"
  - title: "Keyboard Shortcuts · Raycast Manual"
    url: "https://manual.raycast.com/keyboard-shortcuts"
  - title: "Action Panel · Raycast Manual"
    url: "https://manual.raycast.com/action-panel"
---

# 预览文件、定位原件与复制路径

从文件名匹配结果查看元数据、快速查看内容或定位到访达中的原件。

1. 运行 **Search Files**。留空时显示 **Recently Used**，输入部分文件名，带上 `.pdf` 等扩展名可缩小范围。

2. 若在 **Root Search** 已选中文件，按 `⌘K`，选 **Show Details in File Search** 打开元数据面板。

3. 按 `⌘Y` 打开 **Quick Look** 检查文件内容。再按一次即可收起预览。

![⌘Y → 快速预览内容 · ⇧⌘O → 在访达定位 · Copy Path → 取得可粘贴的路径文本](./assets/diagram.svg)

4. 按 `⇧⌘O` 在访达定位文件。也可以在操作面板找 **Show in Finder**。

5. 用 `⌘K → Copy Path` 取得路径文本，可直接粘贴到路径栏。要把文件作为附件发送，则应复制文件本身。

6. 按 `↩` 交给默认 App，按 `⌥⌘O` 打开 **Open With…**，只为本次打开另选 App。
