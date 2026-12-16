---
name: cinema-4d-field-memory
title: "衰退、延迟与冻结修改层"
description: "控制采样权重逐帧消退、滞后变化或向邻近点扩展。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["域", "衰退", "延迟", "冻结"]
sources:
  - title: "Cinema 4D 2026 · Decay"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLDECAY.html"
  - title: "Cinema 4D 2026 · Delay"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLDELAY.html"
  - title: "Cinema 4D 2026 · Freeze"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLPROXIMITY.html"
  - title: "Cinema 4D 2026 · Freeze · Radius"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLPROXIMITY-FIELDLAYER_PROXIMITY_FIELDS_GRP.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 衰退、延迟与冻结修改层

控制采样权重逐帧消退、滞后变化或向邻近点扩展。

- 在顶点贴图启用域，或打开**简易 → 域**。添加球体域并移过采样位置，在该域上方插入修改层。

- **衰退 → 最大**快速记录上升，缓慢释放。效果强度 100% 时可保持峰值。最小模式则改为保留低值。

![衰退 (峰值 → 消退) · 延迟 (弹簧) · 冻结 (扩展与半径)](./assets/controls.svg)

- **延迟**同时过滤上升与下降。平滑抑制突变，弹簧产生振荡。该层先过滤输入，再由效果器变换克隆。

- **冻结 → 扩展**的半径需覆盖相邻采样点。平均模式混合邻域数值。改变点间距后清除已存状态并从头播放。
