---
name: rhino-block-definitions
title: "图块定义、引例与外部连结"
description: "管理图块共享编辑，指定插入定义的几何储存位置。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Block", "Insert", "BlockManager", "BlockEdit", "CreateUniqueBlock", "置入", "连结"]
sources:
  - title: "McNeel · Rhino 8 · Block"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/block.htm"
  - title: "McNeel · Rhino 8 · Insert"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/insert.htm"
---

# 图块定义、引例与外部连结

定义保存几何与基准点，每个图块引例各自保存位置、旋转角和缩放比。

- 用**编辑 → 图块 → 建立图块定义** `_Block`（⌘+B，Windows 用 Ctrl+B）。选物件、指定基准点并命名。原物件会替换为图块引例。

- 用**插入** `_Insert`（⌘+I，Windows 用 Ctrl+I）放置其他引例或文件。选**图块引例**可共享修改，群组中的几何则独立。

![图块定义、引例与外部连结 · 置入 / 连结 / 置入并连结](./assets/controls.svg)

- **置入**保存本地定义，**连结**在加载时读取外部文件，**置入并连结**同时保存几何和更新路径。用**图块定义** `_BlockManager` 的**更新**或浏览按钮重定向丢失的文件。

- 对本地引例用**原地编辑图块** `_BlockEdit`，保存后全部引例更新。要单独修改可先用**建立独立图块** `_CreateUniqueBlock` 分出新定义。
