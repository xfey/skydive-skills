---
name: macos-finder-spring-loading
title: "拖移时弹开载入文件夹"
description: "一次拖移逐层进入文件夹，并调整悬停等待时间。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["弹开载入", "指针控制", "拖放"]
sources:
  - title: "更改指针控制设置 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/unac899/26/mac/26"
  - title: "拖放项目 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mh35852/mac"
---

# 拖移时弹开载入文件夹

一次拖移逐层进入文件夹，并调整悬停等待时间。

1. 前往`系统设置 > 辅助功能 > 指针控制`，在“鼠标与触控板”下打开“弹开载入”。

2. 调整“弹开载入速度”。途经文件夹时容易误开就调慢，需要进入多层目录可调快。

3. 在访达中将所选项目拖到目标文件夹上，保持按住鼠标或触控板，停在高亮的文件夹上。

![悬停 → 打开上层目录 · 保持按住 → 进入子文件夹 · 松开 → 放到目标位置](./assets/diagram.svg)

4. 文件夹打开后继续悬停在下一级。悬停时按空格键可跳过等待，立即打开。

5. 在目标目录空白处松开，项目就放在该层。若在高亮的子文件夹上松开，项目将落入子文件夹。

6. 要强制拷贝，按住 `⌥` 直到放下并留意绿色加号。拖移中按 Esc 可取消。
