---
name: reaper-fx-browser
title: "效果浏览器文件夹与效果链复用"
description: "筛选插件列表，保存动态搜索，调用带顺序和设置的效果链。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["效果浏览器", "智能文件夹", "效果链", "RfxChain"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 111"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=111"
  - title: "REAPER Videos · The Search Filters"
    url: "https://www.reaper.fm/videos.php#27y1nA0gTR4"
---

# 效果浏览器文件夹与效果链复用

1. 点轨道 `FX` 再点 `Add`。在浏览器选 `All Plugins`，在 `Filter` 输入关键词。先选格式或文件夹可缩小搜索范围。

2. 用大写运算符组合条件，如 `delay OR echo` 或 `delay NOT tape`。清空筛选框可查看当前分支全部内容。

3. 右键点 `Folders`，选 `Add folder`，命名后把结果中的插件拖进去。同一插件可放在多个文件夹中。

![各自保存的内容](./assets/diagram.svg)

4. 要做动态列表，新建文件夹时勾选 `Smart folder`，输入筛选表达式。新扫描到的匹配插件会自动出现。

5. 双击结果插入插件。在效果链中拖动条目改变处理顺序，复选框控制单个插件旁通。

6. 在效果窗口按 **⌘S**（**Ctrl+S**）执行 `Save FX Chain…`，也可选 `FX > Save selected FX as chain…`。从浏览器 `FX Chains` 调用 `.RfxChain`。
