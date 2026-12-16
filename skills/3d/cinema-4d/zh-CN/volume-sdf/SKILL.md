---
name: cinema-4d-volume-sdf
title: "体素生成的 SDF 布尔运算与网格化"
description: "先对有符号距离场做布尔运算，再用体积网格提取表面。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["体素生成", "SDF", "加", "减", "相交"]
sources:
  - title: "Cinema 4D 2026 · Volume Builder · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OVOLUMEBUILDER-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Volume Mesher · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OVOLUMETOMESH-ID_OBJECTPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 体素生成的 SDF 布尔运算与网格化

先对有符号距离场做布尔运算，再用体积网格提取表面。

- 按父到子的顺序建立**体积网格 → 体素生成 → 源对象**。将体素类型设为 SDF（有符号距离场）。闭合实体便于区分内外。

- 在生成器的**对象**列表安排运算。A 放底部，B 放在 A 上方，设置 B 的模式。用文件夹先计算局部组合，再与其他层合并。

![加 (A ∪ B) · 减 (A − B) · 相交 (A ∩ B)](./assets/controls.svg)

- **加**保留两者内部，**减**从 A 扣除 B，**相交**只保留共有区域。交换输入可反转差集，移动任一源对象都能更新结果。

- 最小开口应跨越多个体素。体素尺寸 2 cm 时，6 cm 通道仅跨三个采样。先减小体素，再调整体积网格的自适应减面。
