---
name: kicad-excellon-drills
title: "Excellon 镀孔、非镀孔、槽孔与钻孔图"
description: "让镀孔和非镀孔数据与光绘原点一致并保留槽孔形状。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "Excellon", ".drl", "钻孔图", "NPTH"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 钻孔文件"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#drill-files"
  - title: "KiCad 9.0 · PCB 编辑器 · 电路板统计报告"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#board-statistics"
---

# Excellon 镀孔、非镀孔、槽孔与钻孔图

在 PCB 编辑器打开**文件 → 制造输出 → 钻孔文件 (.drl)**，或在绘制窗口单击**生成钻孔文件**。选择 **Excellon**。

- **PTH 与 NPTH** 通常分别输出文件。按板厂要求决定是否合并。盲埋孔还要核对额外的层对文件。

- **原点、单位与零格式**决定坐标解析方式。原点与 Gerber 一致，常规非镜像输出关闭 Y 轴镜像。

![金属化孔、非金属化孔、铣槽](./assets/controls.svg)

- **椭圆孔**通常使用铣槽指令。仅在 CAM 导入器要求另一种槽孔编码时选用替代钻孔模式。

- **生成映射**可创建直观钻孔图。还需生成钻孔文件，并在 Gerber 查看器中与铜层及 `Edge.Cuts` 叠加。
