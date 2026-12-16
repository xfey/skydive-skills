---
name: kicad-differential-pairs
title: "差分对命名、间距与换层"
description: "用匹配的网络后缀进行差分布线，区分耦合间距和常规间距。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "差分布线", "差分对间距", "过孔间距", "非耦合长度"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 差分对布线"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#routing-differential-pairs"
  - title: "KiCad 9.0 · PCB 编辑器 · 网络类"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#board-setup-net-classes"
  - title: "KiCad 9.0 · PCB 编辑器 · 约束子句"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#constraint_clauses"
---

# 差分对命名、间距与换层

在 PCB 编辑器按 **6** 使用**布线 → 布线(差分)**。从任一成员的焊盘、过孔或开放走线端点开始。

- **差分对名称**共用词干，后缀用 `+` / `-` 或 `P` / `N`。`CLK_P` 与 `CLK_N` 匹配，`CLK+` 与 `CLK_N` 无法配对。

- 在**网络类**设置单根线宽、差分对间距及过孔间距。等宽差分线的中心距等于边缘间距加一根线宽。

![差分走线、边缘间距、成对过孔](./assets/controls.svg)

- 按 **V** 以成对过孔换层。为扇出和恢复耦合留出空间，布线器在障碍物附近可能分开两根线。

- **自定义规则**用 `diff_pair_gap` 控制耦合间距，`diff_pair_uncoupled` 限制非耦合长度。其他邻近铜箔还受普通间距约束。
