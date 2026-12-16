---
name: rhino-offset-shell
title: "偏移曲面侧壁、薄壳开口与平面加盖"
description: "从开放表皮生成厚度，或移除指定面形成薄壳。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["OffsetSrf", "Shell", "Cap", "两侧", "实体", "薄壳"]
sources:
  - title: "McNeel · Rhino 8 · OffsetSrf"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/offsetsrf.htm"
  - title: "McNeel · Rhino 8 · Cap"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/cap.htm"
---

# 偏移曲面侧壁、薄壳开口与平面加盖

**曲面 → 偏移曲面** `_OffsetSrf` 沿各处法线量距。点击方向箭头或用**全部反转**换侧。

- **两侧**向每侧偏移距离 d，平行结果间距为 2d。**实体**在相应开放边界之间生成侧壁。

- 单面用**松弛**可保留原控制点结构，距离允许变化。内凹半径小于 d 时可能自交。

![偏移曲面侧壁、薄壳开口与平面加盖 · 两侧 / 实体 / 薄壳](./assets/controls.svg)

- 对简单封闭流形多重曲面使用**实体 → 薄壳** `_Shell`。选要移除的面并输入厚度。有建构历史时可用**编辑厚度**修改。

- 已有平面开口可用**将平面洞加盖** `_Cap`。新面覆盖共面封闭边界，扭曲开口需要另行建面。
