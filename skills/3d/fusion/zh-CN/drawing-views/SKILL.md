---
name: fusion-drawing-views
title: "基础视图、投影视图、剖视图与局部视图"
description: "放置父视图及派生视图、指定剖切线并放大局部区域。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["基础视图", "投影视图", "剖视图", "局部视图"]
sources:
  - title: "Autodesk Fusion · 创建基础视图"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Drawing/files/GUID-CB93FAA6-F363-4F61-A292-F06510F16ADC.htm"
  - title: "Autodesk Fusion · 创建投影视图"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Drawing/files/GUID-CD46E4F6-88EB-4C89-8A32-87B71F210D69.htm"
  - title: "Autodesk Fusion · 创建剖面视图"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Drawing/files/GUID-02A9A02A-B020-4BC3-A818-88BE5DFA6491.htm"
  - title: "Autodesk Fusion · 创建局部视图"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Drawing/files/GUID-D80AF4A8-CC80-4882-B3A0-23258196484B.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 基础视图、投影视图、剖视图与局部视图

**工程图 → 创建 → 基础视图**为一组视图确定模型参考、**方向**、**样式**和**比例**。

- 放置前选可见边或同时显示隐藏边。相切边的可见性决定圆滑过渡处如何显示。双击已放置的视图可编辑设置。

- 按 **P** 调用**投影视图**。选父视图后水平或竖直移动生成主方向视图，斜向移动生成等轴测视图。依次单击放置，按 **Enter** 完成。

![从父视图派生的视图](./assets/controls.svg)

- **创建 → 剖视图**在父视图上指定剖切线。增加中间点形成折弯剖切线，再按 **Enter**。放置时按 **Shift** 切换对齐约束。

- **创建 → 局部视图**先定中心和边界半径。放置放大图并增大**比例**。样式选**从父视图**可继承父视图样式。
