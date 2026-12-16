---
name: cinema-4d-xpresso-driver
title: "XPresso 驱动与范围映射端口"
description: "把自定义控制项连接到目标参数，在节点图中换算取值范围。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["XPresso", "设置驱动", "范围映射", "设置被驱动"]
sources:
  - title: "Cinema 4D 2026 · Set Driven Keys"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5832.html"
  - title: "Cinema 4D 2026 · RangeMapper Operator · Parameters"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/GVRANGEMAPPER-ID_GVPORTS.html"
  - title: "Cinema 4D 2026 · RangeMapper Operator · Node Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/GVRANGEMAPPER-ID_GVPROPERTIES.html"
  - title: "Cinema 4D 2026 · User Data"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5826.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# XPresso 驱动与范围映射端口

把自定义控制项连接到目标参数，在节点图中换算取值范围。

- 在**属性管理器 → 用户数据 → 添加用户数据**创建普通单位的实数滑杆，范围 0 至 100。右击名称，选 **XPressions → 设置驱动**。

- 右击目标参数，用**设置被驱动(绝对)**直接建立关系，或用**设置被驱动(相对)**建立相对映射。打开被驱动对象上自动生成的 XPresso 标签。

![设置驱动 (0 … 100) → 范围映射 (25 → 0.25) → 设置被驱动 (0° … 90°)](./assets/controls.svg)

- 在源输出与目标输入之间插入或编辑**范围映射**。输入下限和上限设 0、100。旋转输出选角度范围，设为 0° 到 90°。

- 样条为直线时，归一化比值为 (x − 下限) ÷ (上限 − 下限)。输入 25 得 22.5°。打开上下限限制可避免端点外推。
