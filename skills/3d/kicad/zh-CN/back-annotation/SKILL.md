---
name: kicad-back-annotation
title: "按位置重新批注与反向更新原理图"
description: "按物理位置重排封装位号，将选定修改回写到符号。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "按位置重新批注", "从 PCB 更新原理图", "反向批注"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 按位置重新批注"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#geographical-re-annotation"
  - title: "KiCad 9.0 · PCB 编辑器 · 从 PCB 更新原理图（反向批注）。"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#back-annotation"
  - title: "KiCad 9.0 · 原理图编辑器 · 选项"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#选项_2"
---

# 按位置重新批注与反向更新原理图

在 PCB 编辑器通过**工具**中的**按位置重新批注**功能，按封装位置排列位号。检查正反两面的拟议变更。

- **排序方向**决定按行或列扫描。坐标栅格可将近似对齐的器件划到同一行或列。

- 用**排除项**保留范围外的位号。指定起始编号后将新位号应用到电路板。

![位置顺序、PCB 位号、更新符号](./assets/controls.svg)

- 在**工具 → 从 PCB 更新原理图**中选择位号、封装、值等字段，仅启用需要回写的类别。

- 用**唯一标识匹配**保留重新编号前后的关联。关闭按位号重新关联，核对变更列表后单击**更新原理图**。
