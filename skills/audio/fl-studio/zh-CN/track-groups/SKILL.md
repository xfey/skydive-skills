---
name: fl-studio-track-groups
title: "轨道编组与锁定到内容"
description: "嵌套播放列表行，联动组静音，固定轨道的绘制来源。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["轨道编组", "锁定到内容", "整组独奏"]
sources:
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# 轨道编组与锁定到内容

1. 在播放列表（**F5**）将子轨放在父轨正下方。右键点击子轨轨道头 >【与上方轨道编组】。向下逐行加入组内。

2. 使用父轨折叠控件收起子行。编组用于整理播放列表，共用音频总线还需在混音器设置路由。

3. 在组内任一静音开关按 **⌥**（**Alt**）左键点击切换整组静音，按同一修饰键右键点击切换整组独奏。

![父轨 → 组内子轨 · 锁定到内容 → 重复固定剪辑 · 解锁 → 跟随选取器](./assets/diagram.svg)

4. 右键点击轨道头 >【锁定到内容】。空行采用首次放入的剪辑，已有内容的行采用出现最多的剪辑。

5. 用绘制工具（**P**）点击时即使选取器已改选，仍放置锁定来源。解除锁定后恢复跟随选取器。

6. 要按组输出文件，执行【播放列表菜单 > 工具 > 导出所有播放列表轨道组】。父轨与子轨一起渲染。若需单独导出一行，先将该行移出组。
