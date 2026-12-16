---
name: kicad-bus-entries
title: "向量总线、组总线与连线入口"
description: "从总线引出指定成员，通过别名复用信号组。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "总线入口", "从总线上展开", "向量总线", "总线别名"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 总线成员"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#bus-members"
  - title: "KiCad 9.0 · 原理图编辑器 · 总线展开"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#bus-unfolding"
  - title: "KiCad 9.0 · 原理图编辑器 · 总线别名"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#bus-aliases"
---

# 向量总线、组总线与连线入口

在原理图编辑器按 **B** 使用**放置 → 绘制总线**。按 **L** 添加标签以定义成员。

- **向量**用两个点表示范围，`D[0..3]` 包含 `D0` 至 `D3`。命名组 `IO{EN D[0..3]}` 中的成员为 `IO.EN` 和 `IO.D0` 至 `IO.D3`。

- 在总线上按 **C** 选择**从总线上展开**。选定成员后放置斜向入口，再定位连线与成员标签。

![总线 D[0..3]、入口 Z、成员 D0 与 D1](./assets/controls.svg)

- 按 **Z** 仅放置连线至总线入口。用 **W** 引出连线并标注完整成员名，入口排列顺序不决定电气连接。

- 在**文件 → 原理图配置 → 总线别名定义**中填写别名和成员列表。用花括号引用别名，如 `{DATA}`，即可展开整组成员。
