---
name: autocad-hatch-boundaries
title: "图案填充边界、孤岛与间隙"
description: "处理嵌套环、微小间隙并重建关联边界。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["孤岛检测", "HATCH", "H", "HE", "HPGAPTOL", "HATCHEDIT", "HPASSOC"]
sources:
  - title: "AutoCAD · HATCH（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-27C104F2-B687-4025-B50B-A58E37329832.htm"
  - title: "AutoCAD · “图案填充创建”功能区上下文选项卡"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-CF9C88AB-CD49-44A4-8A85-C26F60B828DA.htm"
  - title: "AutoCAD · HPGAPTOL（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-E58FDE75-CDB6-4625-83A8-D0BA4CF6A96A.htm"
  - title: "AutoCAD · HATCHEDIT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-2424838A-4B9D-4577-84E7-AE7949DA31AF.htm"
  - title: "AutoCAD for Mac · HATCH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-1842ECE0-F4C5-4AFE-9B33-0C9E04CD5DFA.htm"
---

# 图案填充边界、孤岛与间隙

`HATCH`（`H`）在 Windows 打开**图案填充创建**（Mac **Draw → Hatch**，使用浮动控件或对话框）。**拾取点**从内部点搜索边界。

- **选择**使用指定的对象，需同时选内环。**关联**（`HPASSOC=1`）使新图案填充随边界编辑而变化。

- **孤岛检测 → 普通**逐层交替填充与留空，**外部**到第一层孤岛为止，**忽略**跨过全部内环。

![普通 · 外部 · 忽略](./assets/controls.svg)

- **允许的间隙**（`HPGAPTOL`）忽略不大于指定图形距离的缺口。0 要求闭合，正值不会实际连接端点。

- `HATCHEDIT`（`HE`） → **重新创建边界**从现有填充生成多段线或面域。回答**是**使填充与新边界关联。
