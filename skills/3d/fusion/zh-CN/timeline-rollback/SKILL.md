---
name: fusion-timeline-rollback
title: "时间轴回退、抑制与全部计算"
description: "在历史中插入特征，区分临时回退和持续抑制的效果。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["时间轴标记", "编辑特征", "抑制特征", "全部计算"]
sources:
  - title: "Autodesk Fusion · 使用时间轴"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Designs/files/ASM-USE-TIMELINE.htm"
  - title: "Autodesk Fusion · 计算设计中的参数、特征和部件关系"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-COMPUTE-ALL.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 时间轴回退、抑制与全部计算

参数化设计底部的**时间轴**从左向右排列，标记左侧的特征已计算，右侧步骤暂未执行。

- 向左拖动**时间轴标记**回退。在此创建特征会将其插入变暗的步骤之前。点**移至末尾**重新执行后续历史。

- 右键单击操作并选**编辑特征**更改输入。拖动图标可改变顺序，提供草图或面的特征必须位于使用它们的特征之前。

![特征计算顺序](./assets/controls.svg)

- **抑制特征**会跳过所选操作及依赖特征，即使标记已回到末尾也如此。用**解除抑制特征**恢复。隐藏实体只影响显示。

- 按 **⌘B**（Windows **Ctrl+B**）执行**修改 → 全部计算**。从最早标记警告的特征开始，用**查看警告**定位失效的输入。
