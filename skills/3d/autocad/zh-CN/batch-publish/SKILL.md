---
name: autocad-batch-publish
title: "批量发布多页 PDF 与复用图纸列表"
description: "安排布局顺序、替代页面设置并合并输出，以便重复发布。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["多页 PDF", "PUBLISH", "PDF", "DSD"]
sources:
  - title: "AutoCAD · PUBLISH（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-EE9F55FF-D253-4AEC-B95B-69DA4EBE90E8.htm"
  - title: "AutoCAD · “PDF 发布选项”对话框"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-D51537B5-2F74-47F5-A9AE-046406895417.htm"
  - title: "AutoCAD · 关于发布、传递和归档图纸集"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-1D4AE986-169F-4783-A6B2-18F2C924A1B9.htm"
  - title: "AutoCAD for Mac · PUBLISH (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-BBBA8D8F-7C3C-4A8D-A581-9223D9615AF0.htm"
  - title: "AutoCAD for Mac · About Publishing Sheet Sets"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-082097E3-A53F-4B56-8732-20EB38E1F3D1.htm"
---

# 批量发布多页 PDF 与复用图纸列表

`PUBLISH` 对应 Windows **输出 → 打印 → 批处理打印**或 Mac **File → Batch Publish**。加入图形布局，移除不需要的模型行。

- 输出前调整行顺序。每行默认采用布局设置，可在**页面设置**列指定兼容的命名替代。

- 选择**发布到 → PDF**。Windows 在**发布选项**中勾选**多页文件**并指定文件夹与文件名。取消勾选则每张图纸生成一个 PDF。

![布局 / 3 张 · DSD / 排序 · 单个 PDF / 3 页](./assets/controls.svg)

- 按输出支持情况选择是否包含图层、书签与超链接。矢量质量与光栅质量分别控制不同内容。

- 将图纸列表保存为 `.dsd`。`+PUBLISH` 重新打开含图纸顺序和设置的图形集说明。点**发布**输出队列中的图纸。
