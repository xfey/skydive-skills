---
name: cinema-4d-take-batch
title: "标记场次、渲染令牌与队列任务"
description: "将各版本分配到独立路径，按需立即渲染或加入场景队列。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["场次管理器", "已标记场次", "保存", "渲染队列"]
sources:
  - title: "Cinema 4D 2026 · The Take Manager"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/54507.html"
  - title: "Cinema 4D 2026 · Variable Path and File Names (\"Tokens\")"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/54506.html"
  - title: "Cinema 4D 2026 · Render Queue"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/43084.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 标记场次、渲染令牌与队列任务

将各版本分配到独立路径，按需立即渲染或加入场景队列。

- 在**场次管理器**标记要渲染的行。活动场次决定编辑对象，标记列决定批量范围。每行可指定摄像机和渲染设置，也可继承。

- 按 **⌘B**（Windows **Ctrl+B**）打开渲染设置。在**保存 → 文件**输入 `$prj/$take/$camera_$take`。令牌展开为项目、场次与摄像机名称。动画需保留帧编号。

![已标记场次 (2 个任务) → 保存 ($prj · $take · $camera) → 渲染队列 (开始渲染)](./assets/controls.svg)

- 用**渲染 → 场次 → 渲染已标记场次**依次输出到图片查看器。渲染所有场次会包含未标记行。独立 AOV 路径也需包含场次令牌。

- 批处理先保存项目，在**渲染队列**按标记场次添加场景。对照场次、帧范围和路径列后开始渲染。队列路径覆写优先。
