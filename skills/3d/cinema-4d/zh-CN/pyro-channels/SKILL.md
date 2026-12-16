---
name: cinema-4d-pyro-channels
title: "烟火发射、燃烧与平流"
description: "区分发射源注入的网格通道与解算器输运这些通道的参数。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["烟火", "烟火发射器", "烟火场景", "烟火输出"]
sources:
  - title: "Cinema 4D 2026 · Pyro Emitter Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TPYRO-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Simulation Scene · Pyro Scene"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPBDSCENE-PBDSCENE_GROUP_PYROPROPERTIES.html"
  - title: "Cinema 4D 2026 · Pyro Output · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPYRO-ID_OBJECTPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 烟火发射、燃烧与平流

区分发射源注入的网格通道与解算器输运这些通道的参数。

- 给源对象加**模拟标签 → 烟火发射器**。烟雾开启密度。设置指定局部通道值，添加则逐步累加。发射贴图可限制源区域。

- 开启温度驱动热浮力，开启燃料参与燃烧。在**烟火场景 → 燃料燃烧**比较点火温度与发射温度。只有燃料时可能无法点燃。

![烟火发射器 (燃料与温度) → 烟火场景 (平流) → 烟火输出 (密度与速率)](./assets/controls.svg)

- 根据最薄发射区域选择体素尺寸。移动源出现断层时增加发射器子步骤。解算器的最小和最大子步骤控制帧内输运。

- 在**高级设置 → 平流**中，三次插值比线性保留更多锐利细节，计算量也更大。比较时固定体素尺寸。用**烟火输出**提供所需网格。
