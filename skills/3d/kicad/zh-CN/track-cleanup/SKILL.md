---
name: kicad-track-cleanup
title: "清理冗余走线与无用焊环"
description: "分别清理悬空线段、多余过孔与无用铜环。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "清理走线和过孔", "悬空走线", "移除未使用的焊盘"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 清理走线和过孔"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#cleaning-up-tracks-and-vias"
  - title: "KiCad 9.0 · PCB 编辑器 · 移除未使用的焊盘"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#removing-unused-pads"
  - title: "KiCad 9.0 · PCB 编辑器 · 长度调整的注意事项"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#length_tuning_pitfalls_and_tips"
---

# 清理冗余走线与无用焊环

在 PCB 编辑器打开**工具 → 清理走线和过孔**。按选区、层、网络或网络类筛选，限定修改范围。

- **合并共线走线**简化直线段。移除悬空端可恢复调长所需的点到点拓扑，也会移除有意保留的未完成引出线。

- **多余过孔**包括与孔重叠的重复过孔。删除只连接一层的过孔是另一选项。判断连接前应重填覆铜。

![悬空端、合并共线段、无用焊环](./assets/controls.svg)

- 应用前**查看**拟执行的修改。对仍存在的短路运行 DRC 定位，避免误删走线。

- **工具 → 移除未使用的焊盘**控制过孔和镀通孔焊盘在未连接层上的焊环。在同一对话框恢复所有层可撤销该选择。
