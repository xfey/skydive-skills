---
name: cinema-4d-take-overrides
title: "主场次继承与子场次覆写"
description: "子场次只保存局部改动，共用参数继续继承上级。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["场次管理器", "场次树", "覆写树", "摄像机"]
sources:
  - title: "Cinema 4D 2026 · The Take Manager"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/54507.html"
  - title: "Cinema 4D 2026 · Takes"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/PREFSTAKE-PREF_TAKE_MAIN_GROUP.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 主场次继承与子场次覆写

子场次只保存局部改动，共用参数继续继承上级。

- 执行 **⇧C → 场次管理器**。在主场次设置共用参数。右击父场次选**新子场次**，先激活子场次再覆写。

- 手动控制时，在属性管理器右击参数名选**覆写**，或把参数拖入场次管理器，再修改解锁后的数值。

![场次树 (继承数值) → 覆写树 (局部修改) → 摄像机 (按场次指定)](./assets/controls.svg)

- **自动场次**在参数改变时创建覆写。完成修改后关闭。在覆写树移除条目才能恢复继承，手动填入父级值仍保留局部覆写。

- A 覆写主场次后，子级 A1 继承 A，直到自行覆写同一参数。用摄像机和渲染设置列指定输出，无需复制场景。
