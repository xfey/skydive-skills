---
name: kicad-custom-rules
title: "自定义规则语法与求值顺序"
description: "编写限定作用范围的 .kicad_dru 约束，判断实际生效的规则。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "自定义规则", ".kicad_dru", "track_width", "检查规则语法"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 自定义规则编辑器"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#自定义规则编辑器"
  - title: "KiCad 9.0 · PCB 编辑器 · 自定义规则语法"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#自定义规则语法"
  - title: "KiCad 9.0 · PCB 编辑器 · 约束子句"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#constraint_clauses"
---

# 自定义规则语法与求值顺序

在**文件 → 电路板配置 → 设计规则 → 自定义规则**中编辑工程的 `.kicad_dru` 文件。文件开头只写一次 `(version 1)`。

- **规则**示例限定名为 CLK 的网络类，可输入 `(rule "CLK width" (condition "A.hasNetclass('CLK')") (constraint track_width (min 0.20mm) (opt 0.25mm)))`。

- **条件**用 A 表示当前对象，成对检查时 B 表示另一对象。在规则内加入 `(layer outer)` 可限定外铜层。

![匹配 CLK、最小 0.20 mm、优先检查末条](./assets/controls.svg)

- **min** 与 **max** 限制允许范围，**opt** 指导布线。约束从下往上匹配，具体例外写在通用规则之后。

- 用**检查规则语法**找出阻止 DRC 运行的表达式错误。选中走线，通过**检查 → 约束解析**确认实际线宽约束。
