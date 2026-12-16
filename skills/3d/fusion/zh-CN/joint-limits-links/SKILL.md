---
name: fusion-joint-limits-links
title: "联接运动限制、静止位置与传动比"
description: "限制独立自由度，用运动链接关联转角或直线位移。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["运动限制", "运动链接", "传动联接"]
sources:
  - title: "Autodesk Fusion · 联接运动限制"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/GUID-543C82D9-F1E8-42B3-9C34-31BB108AFAA3.htm"
  - title: "Autodesk Fusion · 传动联接参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/GUID-5C53B081-B3A1-4D2C-8929-9494A9DD08F0.htm"
  - title: "Autodesk Fusion · 运动链接参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/GUID-074622A9-EC62-4A2E-9BBC-DB61748C869F.htm"
---

# 联接运动限制、静止位置与传动比

右键单击联接选**编辑运动限制**。选择**运动轴**分别编辑旋转或平移。

- 启用**最小值**和**最大值**限制行程。**静止**指定区间内的静止位置。**预览运动**单独演示该自由度。

- **设计 → 装配 → 运动链接**将两项联接运动配对。分别选择所需自由度并输入两者对应的行程值。

![联接行程与运动联动](./assets/controls.svg)

- 2:1 减速可填 360° 与 180°。需要相反转向时启用**反转**。导程为 4 mm 时，将 360° 转动与 4 mm 滑动配对。

- **动画演示**预览链接。用**装配 → 传动联接**输入指定角度或距离。导程 4 mm 的链接转四分之一圈对应 1 mm 行程。
