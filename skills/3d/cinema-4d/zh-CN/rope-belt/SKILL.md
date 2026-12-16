---
name: cinema-4d-rope-belt
title: "绳索约束、固定点与绑带标签"
description: "可固定样条点或把它们绑定到运动表面，让其余绳段自由模拟。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["绳索", "固定", "绳索绷带"]
sources:
  - title: "Cinema 4D 2026 · Rope · Tag properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/THAIRSPLINEDYNAMICS-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Rope Belt Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/THAIRCONSTRAINT-ID_TAGPROPERTIES.html"
  - title: "Cinema 4D 2026 · Belt Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/BELTTAG-ID_TAGPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 绳索约束、固定点与绑带标签

可固定样条点或把它们绑定到运动表面，让其余绳段自由模拟。

- 给可编辑样条加**模拟标签 → 绳索**，沿曲线分布实际控制点。仅提高显示插值不会增加解算节点。

- 用半径设碰撞间隙，用弯曲度控制柔顺性。目标长度低于 100% 可收紧绳段。扫描截面直径应匹配模拟直径。

![绳索 (半径与长度) · 固定 (设置端点) · 绳索绷带 (对象与偏移)](./assets/controls.svg)

- 点模式选端点并用**固定 → 设置**。释放可取消所选锚点。随动绑定用**绳索绷带**，链接对象并在靠近目标处设置。

- 影响控制绑定强度，偏移控制间距。布料使用独立的**绑带标签**，通过绑定至和悬停设置。点序改变后应重新绑定。
