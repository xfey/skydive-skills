---
name: fusion-joint-types
title: "联接与按原样联接的自由度"
description: "对齐零部件或保持原位，再选择七种运动类型之一。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["联接", "按原样联接", "自由度"]
sources:
  - title: "Autodesk Fusion · 联接类型"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/GUID-8818AE31-958A-4A59-989B-9875A174C67A.htm"
  - title: "Autodesk Fusion · 创建联接"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/ASM-CREATE-JOINT.htm"
  - title: "Autodesk Fusion · 创建按原样联接"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/ASM-CREATE-AS-BUILT-JOINT.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 联接与按原样联接的自由度

在**设计 → 装配**中，**联接**（**J**）对齐两个联接原点。**按原样联接**（**⇧J**，Windows **Shift+J**）保持现有位置。

- 创建**联接**先选移动件，再选配合件。创建**按原样联接**先选两个已定位的零部件，非刚性类型再指定运动原点。

- **刚性**消除全部相对运动，**旋转**保留一个转动自由度，**滑块**保留一个平移自由度。图中以局部轴为例，T 表示平移，R 表示转动。

![联接自由度](./assets/controls.svg)

- **圆柱**允许绕同一轴旋转并沿该轴平移。**销槽**的旋转轴和平移轴不同。两者都不会自动把行程与转角关联。

- **平面**允许两个面内平移和绕法线旋转。**球**保持中心重合并允许绕三轴旋转。可预览选定运动轴的运动。
