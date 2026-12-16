---
name: autocad-object-snaps
title: "执行对象捕捉与单点替代"
description: "控制捕捉候选点，循环切换标记，暂停并保留捕捉组合。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["对象捕捉", "OSNAP", "F3", "OS", "OSMODE", "END", "MID", "CEN", "PER", "TAN"]
sources:
  - title: "AutoCAD · OSNAP（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-CF5780AD-D1AB-4526-9608-83D7952749E7.htm"
  - title: "AutoCAD · OSMODE（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-DD9B3216-A533-4D47-95D8-7585F738FD75.htm"
  - title: "AutoCAD · 关于使用对象捕捉"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-8F5E5431-9EFB-414E-BC6D-2C65EFB2DAC3.htm"
  - title: "AutoCAD · 功能键参考"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-ACAA0279-047D-458E-889F-60BBFDD40489.htm"
  - title: "AutoCAD for Mac · About Using Object Snaps"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-8F5E5431-9EFB-414E-BC6D-2C65EFB2DAC3.htm"
---

# 执行对象捕捉与单点替代

`OSNAP`（`OS`） → **草图设置 → 对象捕捉**设置执行对象捕捉。**F3** 切换整组模式。Mac 可右击状态栏的对象捕捉并选 **Settings**。

- 提示指定点时悬停，等标记和工具提示标明目标。用 **Tab** 循环切换靶框附近的候选点，显示所需标记时单击。

- `END` 找端点，`MID` 找线段中点，`CEN` 找圆心。将光标移到圆或圆弧的轮廓上即可获取圆心。

![端点 / END · 中点 / MID · 圆心 / CEN](./assets/controls.svg)

- **Shift+右键**选择一次性替代，也可键入 `PER`（垂足）、`TAN`（切点）或 `NON`（无）。下一点恢复执行对象捕捉。

- `INT` 需要实际交点。**外观交点**可取仅在投影中相交的位置。`NEA` 可取最近点，容易抢先捕捉。

- `OSMODE` 按位相加。端点 1、中点 2、圆心 4 合计 7，再加 16384 可暂时禁用所存模式。
