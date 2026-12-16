---
name: cinema-4d-joint-bind-weights
title: "关节链、绑定与蒙皮权重标准化"
description: "创建关节层级，生成蒙皮权重，再逐点重新分配影响。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["权重管理器", "关节工具", "绑定", "自动标准化"]
sources:
  - title: "Cinema 4D 2026 · Joint · Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLCAJOINT-MDATA_MAINGROUP.html"
  - title: "Cinema 4D 2026 · Bind"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/45428.html"
  - title: "Cinema 4D 2026 · Weight Manager · Commands"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OWEIGHTMGR-ID_CA_WEIGHT_MGR_FUNCTION_GROUP.html"
  - title: "Cinema 4D 2026 · Weight Manager · Auto Weight"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OWEIGHTMGR-ID_CA_WEIGHT_MGR_AUTOWEIGHT_GROUP.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 关节链、绑定与蒙皮权重标准化

创建关节层级，生成蒙皮权重，再逐点重新分配影响。

- 执行 **⇧C → 关节工具**。默认用 **⌘+单击**（Windows **Ctrl+单击**）逐级创建关节。重新选早先的关节可分支。根空对象可在链首增加父级。

- 在静止姿态选可编辑网格及参与变形的关节。执行**角色 → 绑定**。权重标签记录各点影响，蒙皮子级负责计算变形。

![关节工具 (⌘ · Ctrl) → 绑定 (权重标签) → 自动标准化 (65% + 35% = 100%)](./assets/controls.svg)

- 在**权重管理器 → 自动权重**选择算法，限制每点影响数后计算。全网格重算可能覆盖手绘结果，可限制到所需点。

- 编辑时开启**命令 → 自动标准化**。两关节共用一点时，一方 65%，另一方占 35%。跨关节平滑前锁定已完成的影响。
