---
name: rhino-edge-diagnostics
title: "外露边缘、非流形接缝与封闭实体修复"
description: "区分损坏物件和开放边界，按边缘连接的面数选择修复方法。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Check", "SelBadObjects", "SelOpenPolysrf", "ShowEdges", "Cap", "Join", "JoinEdge", "外露边缘", "非流形的边缘"]
sources:
  - title: "McNeel · Rhino 8 · ShowEdges"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/showedges.htm"
  - title: "McNeel · Rhino 8 · JoinEdge"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/joinedge.htm"
  - title: "McNeel · Rhino 8 · Join"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/join.htm"
  - title: "McNeel · Rhino 8 · Cap"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/cap.htm"
  - title: "McNeel · Rhino 8 · 选取指令"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/selection_commands.htm"
  - title: "McNeel · Rhino 8 · Check"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/check.htm"
---

# 外露边缘、非流形接缝与封闭实体修复

有效的开放曲面也能通过**检查** `_Check`。封闭性和几何有效性要分别判断。

- 用**选取损坏的物件** `_SelBadObjects` 找检查失败者，用**选取开放的多重曲面** `_SelOpenPolysrf` 找开口。通过**分析 → 边缘工具 → 显示边缘** `_ShowEdges` 定位接缝。

- 选**外露边缘**查看自由边，用**放大 → 下一个**逐处看缺口。**非流形的边缘**连接超过两个面，应检查并去掉内部面或重复面。

![外露边缘、非流形接缝与封闭实体修复 · 外露边缘 / 流形接缝 / 非流形的边缘](./assets/controls.svg)

- 平面封闭洞口用**将平面洞加盖** `_Cap`。错位面重新拟合或修剪后，在公差内**组合** `_Join`。对所得实体重新查看边缘。

- **组合两个外露边缘** `_JoinEdge` 强制建立连接关系。即使外露边缘显示已消失，几何间隙仍在，后续求交仍可能出错。
