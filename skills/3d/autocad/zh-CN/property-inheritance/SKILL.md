---
name: autocad-property-inheritance
title: "随层、随块与特性匹配"
description: "去除显式替代，或有选择地复制对象特性。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["特性匹配", "SETBYLAYER", "MA", "MATCHPROP", "ByLayer", "ByBlock"]
sources:
  - title: "AutoCAD · SETBYLAYER（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-A9D9FF14-4EF6-4A25-B0F4-506C6B792E9E.htm"
  - title: "AutoCAD · MATCHPROP（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-BD476C7C-2CA4-4FB2-8A9E-EAAD5A072445.htm"
  - title: "AutoCAD · 块对象特性参考"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-25E9F20C-D146-426C-8815-37DF48D2D33F.htm"
  - title: "AutoCAD · “特性”选项板"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-DidYouKnow/files/GUID-94C065AB-FF9E-4752-B778-23D2FBB87E18.htm"
  - title: "AutoCAD for Mac · MATCHPROP (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-BD476C7C-2CA4-4FB2-8A9E-EAAD5A072445.htm"
---

# 随层、随块与特性匹配

打开**特性**（Windows **Ctrl+1**，Mac 特性检查器 **⌘5**）。分别查看颜色、线型和线宽，同一选择中可同时存在继承值和显式值。

- **随层**继承所属层。显式颜色保持固定。块内的**随块**继承块参照对应特性。

- Windows `SETBYLAYER` → **设置**限制清除的替代类型。选未锁定对象，再决定是否也转换 ByBlock 特性。

![随层 / 图层色 · 随块 / 参照色 · 显式 / 固定色](./assets/controls.svg)

- **包括块**可能更改共享定义并影响其他插入实例。保留块内有意设置的替代时应关闭。

- `MATCHPROP`（`MA`，Mac **Modify → Match Properties**）先选源对象。指定目标前输入 `S` 打开**设置**。

- 取消**图层**可保留目标所在层。匹配随层颜色复制的是继承方式，实际显示颜色仍可能不同。
