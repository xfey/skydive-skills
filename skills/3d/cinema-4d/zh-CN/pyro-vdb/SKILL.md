---
name: cinema-4d-pyro-vdb
title: "烟火输出的 VDB 序列与 Upres"
description: "先缓存可重复使用的基础模拟，再为另一套序列增加高频细节。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["烟火", "烟火输出", "缓存路径", "Upres"]
sources:
  - title: "Cinema 4D 2026 · Pyro Output · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPYRO-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Pyro Output · Cache"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPYRO-PYRO_OBJECT_CACHE_GROUP.html"
  - title: "Cinema 4D 2026 · Simulation Scene · Pyro Scene"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPBDSCENE-PBDSCENE_GROUP_PYROPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 烟火输出的 VDB 序列与 Upres

先缓存可重复使用的基础模拟，再为另一套序列增加高频细节。

- 选**烟火输出 → 对象**。密度用于不透明度，温度用于热辐射着色，速率用于运动矢量或 Upres。**导出时**可在缓存时写入通道。

- 使用 Upres 时包含**速率**并关闭蒙版速率。速率网格不完整会让烟雾之外的区域缺少输运信息。

![烟火输出 (未遮罩的速率) → 缓存路径 (.vdb) → Upres (系数 2)](./assets/controls.svg)

- 在**缓存**设置模板文件名。单个输出用缓存，多个输出用缓存场景。在缓存路径选中生成的 OpenVDB 序列并启用回放。

- 选 **Upres 活动缓存**。系数 2 使体素边长减半。用额外倍频和噪波强度调整细节。改变整体运动仍需回到基础模拟。
