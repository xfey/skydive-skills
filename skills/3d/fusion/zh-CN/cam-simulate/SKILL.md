---
name: fusion-cam-simulate
title: "刀具路径仿真、毛坯比较与碰撞检查"
description: "将仿真毛坯与模型比较，跳到时间轴相应位置查看验证问题。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["仿真", "验证", "碰撞"]
sources:
  - title: "Autodesk Fusion · 制造的仿真"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/GUID76F8D8EF-2725-4203-944B-B9345936DDDB.htm"
  - title: "Autodesk Fusion · 工作流：使用机床仿真制造操作"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-SIMULATE-OPERATIONS.htm"
  - title: "Autodesk Fusion · 工作流：在不使用机床的情况下仿真制造操作"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-SIMULATE-OPERATIONS-WITHOUT-MACHINE.htm"
  - title: "Autodesk Fusion · 在仿真过程中检查问题"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-SIMULATE-DISPLAY-ISSUES.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 刀具路径仿真、毛坯比较与碰撞检查

在**制造**的浏览器中选择设置或操作。按 **⌘G**（Windows **Ctrl+G**）重新生成已更改的刀具路径。

- **操作 → 仿真**播放刀具运动和材料去除。铣削设置关联机床模型时，选**使用机床进行仿真**可计入机床运动学与行程限制。

- 在**显示**中选**毛坯 → 着色 → 比较**，查看相对设计多余或缺少的材料。可用截面分析查看内部差异。

![仿真评估的对象](./assets/controls.svg)

- 播放与验证分别运行。**跳过可视化毛坯仿真的碰撞检测**可让动画阶段省略检查，后台验证仍会报告碰撞。

- 打开**信息 → 问题**。时间轴红色标记为错误，橙色标记为警告。选择问题可将仿真定位至对应移动。
