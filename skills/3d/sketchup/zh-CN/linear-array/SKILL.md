---
name: sketchup-linear-array
title: "直线复制阵列的间距与总长"
description: "用移动工具按步距连续复制，或在两端之间等分布置。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["移动", "复制", "直线阵列", "测量框"]
sources:
  - title: "SketchUp · 移动实体"
    url: "https://help.sketchup.com/zh-cn/sketchup/moving-entities-around"
  - title: "SketchUp · Using the Measurements Box"
    url: "https://help.sketchup.com/zh-cn/using-measurements-box"
  - title: "SketchUp · 速查卡"
    url: "https://help.sketchup.com/zh-cn/quick-reference-cards"
---

# 直线复制阵列的间距与总长

预选几何体，选**工具 → 移动**（`M`），点按 **⌥**（Windows **Ctrl**）直到光标出现加号。单击基点并定向。

- 单击定位首个副本，或输入步距如 `600mm` 并回车。保持移动工具激活，直接键入阵列表达式，观察**测量框**。

- **外部阵列**输入 `*4` 或 `x4`（也可用 `4x`）。共复制四个，含首个副本。加上原件，五个位置分别为 0、600、1200、1800、2400 mm。

![×4  ·  重复步距 · /4  ·  等分总长](./assets/controls.svg)

- **内部阵列**先把首个副本放在远端，如 `2400mm`。输入 `/4`（也可用 `4/`）得到四段，之间新增三个副本，间距为 600 mm。

- 开始其他操作前可以重输乘数或除数。含两端在内共需 **N** 个位置时，除数用 **N − 1**。

- 后续需同步修改几何体时，先制作组件。在同一编辑环境内，散边的副本若相接可能立即粘连。
