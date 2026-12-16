---
name: autocad-dynamic-orientation
title: "翻转、对齐与极轴拉伸"
description: "用块参数控制镜像、自动定向或双自由度夹点。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["极轴拉伸", "BPARAMETER", "动态块", "BACTION", "BEDIT"]
sources:
  - title: "AutoCAD · BPARAMETER（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-E4460179-F0FC-4AC6-85D7-35B05D018D16.htm"
  - title: "AutoCAD · BACTION（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-98CCB318-60F6-46C9-8F90-C2B8614553C4.htm"
  - title: "AutoCAD · 关于极轴拉伸动作"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-D48A291E-3085-4B16-B969-20CBD000501B.htm"
  - title: "AutoCAD · 关于翻转动作"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-4B1B28A3-2E87-4EF4-AC01-2BB1C9116D04.htm"
  - title: "AutoCAD for Mac · About Adding Parameters to Dynamic Blocks"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-32F695C5-22D4-4C79-AB69-A18A6464D547.htm"
---

# 翻转、对齐与极轴拉伸

在 `BEDIT` 用 `BPARAMETER` 添加参数并查看夹点。**翻转**用两点定义反射线，再指定标签位置。

- 用 `BACTION` 关联**翻转**动作。选择需参与镜像的对象和相关参数。排除的构件保持原位。

- 在特性中命名两种翻转状态。单击箭头夹点使选定子集在两种状态间切换。

![翻转 / 轴线 · 对齐 / 相切 · 极轴 / 长度与角度](./assets/controls.svg)

- **对齐**指定基点与方向，设为相切或垂直。将夹点拖到适用边上即可使整个参照定向，无需附加动作。

- **极轴**参数提供相对基点的距离和角度。在活动端关联**极轴拉伸**，绘制窗交框并选择受影响对象。

- 在仅旋转对象提示下选择需转动但保持形状的细部。在块参照上分别改变角度与长度。
