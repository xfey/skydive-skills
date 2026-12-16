---
name: fusion-ground-rigid-group
title: "固定到父对象、固定与刚性组"
description: "将零部件锁定到设计坐标，或在移动的部件中保持相对位置。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["固定到父对象", "固定", "刚性组"]
sources:
  - title: "Autodesk Fusion · 固定到父对象"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/ASM-GROUND-TO-PARENT.htm"
  - title: "Autodesk Fusion · 固定和取消固定零部件"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/ASM-GROUND-TO-PARENT-COMMAND.htm"
  - title: "Autodesk Fusion · 固定"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/ASM-PIN.htm"
  - title: "Autodesk Fusion · 创建零部件的刚性组"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Assemble/files/ASM-CREATE-RIGID-GROUP.htm"
---

# 固定到父对象、固定与刚性组

需要固定零部件时，在**浏览器**右键单击零部件，根据要保持相对静止的坐标系选择命令。

- **固定到父对象**将子级恢复到相对父级的初始位置。移动父级时子级随动。**从父对象取消固定**可解除此关系。

- 首个子零部件和粘贴的零部件可能已固定到父对象。创建联接时，第一个选中的零部件可自动解除固定，第二个仍保持固定。

![固定在哪个坐标系中](./assets/controls.svg)

- **固定**将当前位置锁定在顶层设计坐标系中并创建时间轴特征。用**取消固定**恢复运动。

- **设计 → 装配 → 刚性组**保持所选零部件间的相对位置，整组仍可移动。子级也应一起刚性移动时才勾选**包含子零部件**。
