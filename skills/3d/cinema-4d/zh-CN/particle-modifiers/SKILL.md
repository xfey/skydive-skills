---
name: cinema-4d-particle-modifiers
title: "粒子数据映射器、碰撞与终止"
description: "将一种粒子属性映射到另一种，并把接触后的粒子转入新群组单独处理。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024.4–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["粒子", "数据映射器", "碰撞", "终止"]
sources:
  - title: "Cinema 4D 2026 · Data Mapper · Data Mapper"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPDATAMAPPER-FP_DATAMAPPER_GROUP.html"
  - title: "Cinema 4D 2026 · Collide · Collide"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPCOLLIDE-FP_COLLIDE_OBJECT_GROUP.html"
  - title: "Cinema 4D 2026 · Kill · Object"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPKILL-FP_KILL_OBJECT_GROUP.html"
  - title: "Cinema 4D 2026 · Particle Modifiers"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFP_Modificators_Main.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 粒子数据映射器、碰撞与终止

将一种粒子属性映射到另一种，并把接触后的粒子转入新群组单独处理。

- 在粒子群组下创建**数据映射器**。来源选属性，读取速度矢量并提取长度作为速率。属性输出选半径。

- 输入上下界取 0 和 100，输出取 1 和 3 cm。直线样条且完全混合时，输入 50 得 2 cm。限制保留端值，重复循环区间。

![数据映射器 (速率 → 半径) → 碰撞 (接触时切换) → 终止 (概率)](./assets/controls.svg)

- 在**碰撞**中选择模拟标签或指定碰撞几何。反弹控制法向回弹，动态摩擦减慢切向运动。多次接触时提高碰撞迭代。

- 启用接触时切换并指定目标群组。将**终止**放到该群组下，用概率或域限制。无限制的根级终止可能在接触前就移除粒子。
