---
name: autocad-dynamic-stretch
title: "动态块的线性拉伸夹点"
description: "将距离参数绑定到拉伸框并约束夹点取值。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["线性参数", "BPARAMETER", "动态块", "BACTION", "BEDIT", "BTESTBLOCK"]
sources:
  - title: "AutoCAD · BPARAMETER（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-E4460179-F0FC-4AC6-85D7-35B05D018D16.htm"
  - title: "AutoCAD · BACTION（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-98CCB318-60F6-46C9-8F90-C2B8614553C4.htm"
  - title: "AutoCAD · 创建可拉伸动态块"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-DidYouKnow/files/GUID-4005A6BB-388A-4EC7-BF17-555F1E6C137C.htm"
  - title: "AutoCAD · 关于为动态块指定数值集"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-FF304B11-A89E-4C28-945A-8D1443D85848.htm"
  - title: "AutoCAD for Mac · About Adding Actions to Dynamic Blocks"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-62CB485F-8608-4337-9728-DF520472D839.htm"
---

# 动态块的线性拉伸夹点

在 `BEDIT` 中用 Windows **块编写选项板 → 参数 → 线性**，或 `BPARAMETER` → **线性**。先定固定端，再定活动端。

- 放置标签。在参数特性中命名距离，将**夹点数**设为 1 实现单侧调节。

- 运行 `BACTION`，按提示选线性参数、**拉伸**及活动关键点。参数记录距离，动作负责改变几何对象。

![线性参数 · 拉伸框 · 夹点位移](./assets/controls.svg)

- 拉伸框圈住要移动的端点，再选择所有受影响的对象。入框顶点拉伸，完全框入且选中的细部整体移动。

- 参数**数值集**可指定列表，或最小值、最大值和增量。辅助动作的**距离乘数**设为 0.5 时，其选择集只移动一半。

- Windows 用 `BTESTBLOCK` 在编辑器内测试夹点。Mac 保存并关闭编辑器，再拖动已插入参照的夹点。
