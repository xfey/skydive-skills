---
name: kicad-no-connect
title: "悬空引脚与无连接标志"
description: "标记特定引脚有意悬空，区分可留空与禁止连接。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "无连接标志", "未连接引脚", "电气规则检查", "Q"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 无连接标志"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#no-connection-symbols"
  - title: "KiCad 9.0 · 原理图编辑器 · 引脚电气类型"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#pin-electrical-types"
  - title: "KiCad 9.0 · 原理图编辑器 · ERC 连接检查"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#connections_erc_checks"
---

# 悬空引脚与无连接标志

在原理图编辑器将光标移到引脚外端，按 **Q** 使用**放置 → 放置 '无连接' 标志**。叉号应位于电气端点。

- **空引脚**可能产生 ERC 标记。无连接标志仅说明当前实例的处理方式，不改变库符号。

- **已经接线的引脚**若带标志可能引发另一项违规。用 **W** 连线前，先选中并删除叉号。

![悬空端点、有意悬空、已接线](./assets/controls.svg)

- 坐标相同的**堆叠引脚**通常相连。无连接标志可阻止堆叠引脚之间的自动连接。

- 在符号库中把引脚电气类型设为**未连接**会作用于所有实例，适用于器件规格明确要求悬空的端子。
