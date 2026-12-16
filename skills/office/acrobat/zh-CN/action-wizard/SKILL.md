---
name: acrobat-action-wizard
title: "动作向导的步骤、提示与文件夹输出"
description: "为一组文件串联 OCR、水印、优化、印前检查与保存操作。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["动作向导", "使用指引式操作", "指定设置", "提示用户"]
sources:
  - title: "使用指引式操作 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/action-wizard-acrobat-pro.html"
  - title: "识别扫描文档中的文本"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/scan-documents-to-pdfs/recognize-text.html"
  - title: "使用“印前检查”工具更正问题区域 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/correcting-problem-areas-preflight-tool.html"
---

# 动作向导的步骤、提示与文件夹输出

为一组文件串联 OCR、水印、优化、印前检查与保存操作。

1. 选`所有工具 > 使用指引式操作`，在**添加和管理**下选**动作 > 新建动作**（经典界面`工具 > 动作向导 > 新建动作`）。在**创建新动作**选择文件夹，或留到运行时指定输入。

2. 在**选择要添加的工具**中双击任务。在**要显示的动作步骤**中把 OCR 移到水印之前，避免识别水印文字。优化放到最终印前检查配置之前，以免后续压缩破坏修正结果。

![输入文件夹 → OCR → 水印 · 处理 → 优化 → 印前检查 · 保存 → 输出文件夹](./assets/action-wizard.svg)

3. 用**指定设置**配置识别语言、水印位置和含所需修正的印前检查配置文件。**提示用户**会暂停等待选择。添加**保存**步骤，设独立输出目录及文件名规则。

4. 保存动作并命名。从动作列表选中它，在**要处理的文件 > 添加文件**指定范围，再点**开始**。**停止**会保留已处理的输出，用**继续**恢复批处理。点**完成**前查阅**完整报告**中的跳过项或失败项。
