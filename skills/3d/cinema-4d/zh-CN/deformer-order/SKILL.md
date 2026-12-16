---
name: cinema-4d-deformer-order
title: "变形器作用范围、控制框与计算顺序"
description: "同级变形器按对象管理器中的先后顺序处理父级的点。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["对象管理器", "弯曲", "螺旋"]
sources:
  - title: "Cinema 4D 2026 · Deformer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5460.html"
  - title: "Cinema 4D 2026 · Bend Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OBEND-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Twist Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OTWIST-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · FFD Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFFD-ID_OBJECTPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 变形器作用范围、控制框与计算顺序

同级变形器按对象管理器中的先后顺序处理父级的点。

- 选网格后 **⇧+单击**弯曲。用匹配到父级调整控制框，让局部 Y 轴顺着长度方向，并沿该方向增加网格分段。

- **限制**在控制框长度内弯曲，两端直线延伸。**框内**只影响框中的点。**无限**在框外继续弯曲。

![对象管理器 (从上到下) → 弯曲 (局部轴) → 螺旋 (已弯曲的输入)](./assets/controls.svg)

- 把螺旋与弯曲放在同一缩进，螺旋排在下方就会处理弯曲后的结果。交换两行可颠倒顺序。空对象下的变形器可影响该分支内的网格。

- 局部塑形可用 **FFD** 包住网格，在点模式移动晶格点。控制框分段决定手柄数量，网格自身分段决定变形精度。
