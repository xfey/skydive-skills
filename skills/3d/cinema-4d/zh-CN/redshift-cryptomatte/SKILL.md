---
name: cinema-4d-redshift-cryptomatte
title: "Cryptomatte 名称、拼图遮罩 ID 与 Z 深度"
description: "按合成需要选择名称拾取、指定 RGB 覆盖率或数值距离。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["AOV", "Redshift", "Cryptomatte", "拼图遮罩", "深度"]
sources:
  - title: "Redshift · Cryptomatte"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Cryptomatte.html"
  - title: "Redshift · Integrated AOVs"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Integrated+AOVs.html"
  - title: "Redshift · Intro to AOVs"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Intro+to+AOVs.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# Cryptomatte 名称、拼图遮罩 ID 与 Z 深度

按合成需要选择名称拾取、指定 RGB 覆盖率或数值距离。

- 在 **Redshift AOV 管理器**添加两个不同名的 Cryptomatte。对象蒙版的 ID 类型选 Node Name，材质蒙版选 Material Name。避免使用难以区分的重名条目。

- 启用 **OpenEXR 直接输出**并保留元数据。仅用 Cinema 4D 多通道可能看得到伪彩色，却缺少拾取数据。合成时用 Cryptomatte 读取器选择名称。

![Cryptomatte (直接输出) · 拼图遮罩 (R 1 · G 2 · B 3) · 深度 (Z → 0 … 1)](./assets/controls.svg)

- **拼图遮罩**选对象 ID 或材质 ID，分别填写红、绿、蓝对应值。ID 1、2、3 可得三个覆盖蒙版，更多分组需另加通道。

- 添加**深度**，从红通道读取 Z 距离。深度效果保留浮点世界数值。要得到 0–1 蒙版用 Z Normalize 并指定近远范围。跳过显示变换。
