---
name: kicad-update-pcb
title: "从原理图更新 PCB 与重建封装关联"
description: "传递网络和封装变化，保留已布局器件的关联关系。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "从原理图更新 PCB", "正向批注", "重新关联", "F8"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 从原理图更新 PCB（正向批注）"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#从原理图更新_pcb正向批注"
  - title: "KiCad 9.0 · 原理图编辑器 · 重新关联符号与封装"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#re-linking"
  - title: "KiCad 9.0 · PCB 编辑器 · 从原理图更新 PCB（正向批注）"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#forward-annotation"
---

# 从原理图更新 PCB 与重建封装关联

在工程的任一编辑器按 **F8** 打开**工具 → 从原理图更新 PCB**。查看拟执行的修改后单击**更新 PCB**。

- 默认以**唯一标识**关联符号与封装。重新批注后保留此映射，让已有封装获得新位号。

- 仅在两端位号一致且关联丢失时使用**按位号重新关联**。位号互换可能导致封装绑定错误。

![原理图、固定标识、PCB 封装](./assets/controls.svg)

- **替换封装**应用更改后的库分配。删除未匹配封装是独立选项，需核对移除列表中仅存在于电路板的机械件。

- **关闭**后新增封装会跟随光标等待放置。变更的连接会显示在飞线中，可能需要重新布线。
