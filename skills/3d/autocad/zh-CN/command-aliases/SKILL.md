---
name: autocad-command-aliases
title: "工作空间、选项板与 PGP 命令别名"
description: "区分两平台的命令输入与选项板快捷键，加载自定义别名。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["命令别名", "WORKSPACE", "ALIASEDIT", "WBLOCK", "REINIT", "CUI", "PGP"]
sources:
  - title: "AutoCAD · WORKSPACE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-8B5DFCAD-7CE6-4C57-9CA3-5243E54D5EB1.htm"
  - title: "AutoCAD · ALIASEDIT (Express Tool)"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-34DAD04D-7CA2-43B6-9287-885E61B7C918.htm"
  - title: "AutoCAD · 管理命令别名的步骤"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Customization/files/GUID-D4CACED6-DFBA-43C3-BC42-8D980AB3AE75.htm"
  - title: "Autodesk · AutoCAD 键盘命令和快捷键指南"
    url: "https://www.autodesk.com.cn/shortcuts/autocad"
  - title: "AutoCAD for Mac · Parts of the User Interface"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-625D0F08-A320-48A1-9E36-01F06CF51502.htm"
---

# 工作空间、选项板与 PGP 命令别名

Windows 从**切换工作空间 → 草图与注释**恢复二维功能区。使用实体工具时选**三维建模**。`WORKSPACE` → **另存为**可保存布局。

- Mac 用 **⌘1** 切换工具集 (Tool Sets)，**⌘3** 切换命令行，**⌘5** 切换特性检查器。Windows 用 **Ctrl+9** 切换命令行，**Ctrl+1** 切换特性。

- 在空闲命令提示下键入别名并按 **Enter**。命令运行时字母可代表选项，例如 `W` 启动 `WBLOCK`，在“选择对象”提示下表示**窗口**。

![命令提示 / W > WBLOCK · 选择对象 / W > 窗口](./assets/controls.svg)

- Windows 从**管理 → 自定义 → 编辑别名 → 编辑别名**打开 `acad.pgp`。在用户定义区追加 `RV, *REVCLOUD`，同名时最后一项生效。

- 运行 `REINIT` 并勾选 **PGP 文件**，也可用扩展工具 `ALIASEDIT`。别名用于启动命令，组合键另在 `CUI` 中指定。

- Mac 从 **Tools → Customize → Edit Command Aliases (PGP)** 运行 `ALIASEDIT`。点 **Apply** 保存到 `acaduser.pgp`，用 **Reveal in Finder** 定位文件。
