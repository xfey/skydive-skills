---
name: fusion-extrude
title: "拉伸起点、范围、锥度与操作"
description: "独立于轮廓定位拉伸起点，控制拉伸体积与已有实体的关系。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["拉伸", "薄拉伸", "目标对象", "锥度角"]
sources:
  - title: "Autodesk Fusion · 拉伸实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-EXTRUDE-SOLID.htm"
  - title: "Autodesk Fusion · 拉伸参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-REF-EXTRUDE.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 拉伸起点、范围、锥度与操作

按 **E** 打开**设计 → 实体 → 创建 → 拉伸**，选择闭合区域或平整面。**薄拉伸**可为开放或闭合轮廓添加壁厚。

- **开始**可选**轮廓平面**、数值**偏移**或面和平面等**对象**。正向偏移 2 mm 再拉伸 6 mm，终点距轮廓 8 mm。

- **两侧**分别设定范围。选**对称**时输入 6 mm，**半长**得到总长 12 mm，**全长**得到总长 6 mm。

![从偏移位置拉伸](./assets/controls.svg)

- **距离**固定深度，**目标对象**跟随选定边界，**全部**贯穿该方向上的可见实体。**锥度角**使侧壁倾斜，改变正负号可反转倾斜方向。

- **合并**增加材料，**剪切**去除材料，**相交**只留重叠部分。**新建实体**在激活零部件中保留独立实体，**新建零部件**则建立独立装配对象。
