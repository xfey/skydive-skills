---
name: cinema-4d-particle-groups
title: "基础发射器、粒子群组与缓存范围"
description: "Cinema 4D 2024.4 起可控制出生速率、寿命和修改器所影响的粒子范围。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024.4–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["粒子", "基础发射器", "修改器", "缓存对象"]
sources:
  - title: "Cinema 4D 2026 · Basic Emitter · Emission"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPSTANDARDEMITTER-FP_STANDARDEMITTER_SOURCE.html"
  - title: "Cinema 4D 2026 · Basic Emitter · Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPSTANDARDEMITTER-FP_EMITTER_ATTRIBUTES.html"
  - title: "Cinema 4D 2026 · Particle Modifiers"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFP_Modificators_Main.html"
  - title: "Cinema 4D 2026 · Particle Group · Cache"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPGROUP-SIMULATION_CACHE_GROUP.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 基础发射器、粒子群组与缓存范围

Cinema 4D 2024.4 起可控制出生速率、寿命和修改器所影响的粒子范围。

- 用 **⇧C → 基础发射器**。发射页可在开始帧一次发射指定数量、按速率持续发射，或按持续时间和间隔脉冲发射。30 fps 下每秒 120 个平均每帧 4 个。

- 在**属性**限制寿命。每秒稳定发射 120 个、寿命两秒、没有额外移除时约有 240 个存活。变化量可分散到期时间。

![基础发射器 (每秒 120 个) → 修改器 (子级范围) → 缓存对象 (Alembic)](./assets/controls.svg)

- 指定发射器的粒子群组。场景根级修改器可影响所有群组，放在某群组下则限制范围。多个发射器可共用同一群组。

- 在**粒子群组 → 缓存**指定 Alembic 路径并缓存对象。群组间存在交互时用缓存场景。启用缓存后可拖动时间轴并计算运动模糊。
