---
name: fusion-cam-drilling
title: "钻孔选择、孔底深度与啄钻循环"
description: "按直径归组孔位，设置全直径穿透，区分断屑与退刀排屑循环。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["钻孔", "底部高度", "循环类型"]
sources:
  - title: "Autodesk Fusion · 生成钻孔刀具路径"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/LP-STEP-IRONSTRATEGY_DRILL.htm"
  - title: "Autodesk Fusion · 钻孔参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-REF-DRILL-CMD.htm"
  - title: "Autodesk Fusion · 钻孔循环参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-REF-DRILLING-CYCLES.htm"
---

# 钻孔选择、孔底深度与啄钻循环

在**制造 → 铣削 → 钻孔**中启动**钻孔**，选刀后拾取圆柱面、圆边或草图位置。

- **选择相同直径**扩展选孔范围。**按深度排序**将相同深度放在一起。两侧可达的通孔还应区分加工方向。

- 选面时 Fusion 可识别**孔底部**。若选边或草图，需明确指定**高度 → 底部高度**。单独的孔口边无法确定深度。

![钻入深度与退刀运动](./assets/controls.svg)

- **刀尖穿过底部钻孔**让钻尖越过底面，直至完整直径到达底面。读取仿真深度时要计入钻尖额外行程。

- 在**循环 → 循环类型**中，普通钻孔连续进给，断屑循环短距离回退，啄钻则在分次钻入之间退刀排屑。循环输出由后处理器决定。
