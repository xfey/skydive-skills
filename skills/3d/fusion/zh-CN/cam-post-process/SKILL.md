---
name: fusion-cam-post-process
title: "NC 程序、后处理器选择与操作顺序"
description: "组合已生成的刀具路径，为控制系统选择输出格式并保持工序依赖关系。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["后处理", "NC 程序", "后处理器特性"]
sources:
  - title: "Autodesk Fusion · 创建 NC 程序"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-NC-PROGRAM-STEPS.htm"
  - title: "Autodesk Fusion · 后处理制造操作"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-POST-PROCESS-OPERATIONS.htm"
  - title: "Autodesk Fusion · 选择后处理器"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-REF-NC-PROGRAM-POST-SELECTION.htm"
  - title: "Autodesk Fusion · NC 程序参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-CAM/files/MFG-REF-NC-PROGRAM.htm"
---

# NC 程序、后处理器选择与操作顺序

**制造 → 设置 → 创建 NC 程序**可保存操作分组。**操作 → 后处理**打开 NC 程序对话框以输出文件。

- 激活设置并生成操作后，在**设置 → 后处理器**中选择与机床及控制系统相符的后处理器。**后处理器特性**随选择变化。

- **名称/编号**标识程序，**文件名**与**输出文件夹**指定文件位置。机床程序号可以与磁盘文件名不同。

![从刀具路径到 NC 输出](./assets/controls.svg)

- **操作**默认包含激活设置。取消不输出的操作。**重新排序以最小化换刀**会按刀具分组，存在前序去料依赖时应保留工序顺序。

- 启用**在浏览器中创建**保留 NC 程序，启用**在编辑器中打开 NC 文件**显示结果。执行后处理即可将选中操作转换成 NC 代码。
