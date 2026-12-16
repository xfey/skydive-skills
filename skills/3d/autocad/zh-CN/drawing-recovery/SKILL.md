---
name: autocad-drawing-recovery
title: "图形核查与文件修复"
description: "检查已打开的图形数据库，或修复损坏的图形及参照。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["图形修复", "AUDIT", "RECOVER", "RECOVERALL", "AUDITCTL"]
sources:
  - title: "AutoCAD · AUDIT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-62DDB935-61B1-49DA-8238-3EF1CC45259B.htm"
  - title: "AutoCAD · RECOVER（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-78F5B1AB-583F-410F-85DA-6D03768832C8.htm"
  - title: "AutoCAD · RECOVERALL（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-3925BB47-5AB2-4BDB-A5D7-54CF8008B18C.htm"
  - title: "AutoCAD · 还原、修复和恢复图形"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-DidYouKnow/files/GUID-C62ED04D-3638-4EFE-ADA1-5677F7DE7835.htm"
  - title: "AutoCAD for Mac · RECOVER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-78F5B1AB-583F-410F-85DA-6D03768832C8.htm"
---

# 图形核查与文件修复

`AUDIT` 检查当前图形数据库。提示是否更正检测到的错误时，选**否**仅报告，选**是**尝试更正。

- 在命令历史查看发现及修复的错误。`AUDITCTL=1` 写入 `.adt` 详细报告，记录问题与处理措施。

- `AUDIT` 把当前空间中有问题的对象置于上一个选择集。在选择提示下输入 `P` 可定位仍存在的对象。

![已打开 / AUDIT · 文件 / RECOVER · 主图与外部参照](./assets/controls.svg)

- `RECOVER` 选择损坏文件，提取可读数据后打开结果。正常打开失败或核查仍有错误时使用。

- Windows `RECOVERALL` 同时修复附着的外部参照。查看逐文件结果，用不同名称另存修复图后再决定是否替换原件。
