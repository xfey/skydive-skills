---
name: acrobat-accessibility-check
title: "辅助工具检查与手动复核"
description: "按页运行检查，区分规则状态并修复标题与标签问题。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["为辅助功能做好准备", "完整检查", "辅助工具检查器"]
sources:
  - title: "创建和验证 PDF 辅助工具 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/create-verify-pdf-accessibility.html"
  - title: "创建具有辅助工具的 PDF"
    url: "https://helpx.adobe.com/cn/acrobat/using/creating-accessible-pdfs.html"
  - title: "使用指引式操作 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/action-wizard-acrobat-pro.html"
---

# 辅助工具检查与手动复核

按页运行检查，区分规则状态并修复标题与标签问题。

1. 选`所有工具 > 为辅助功能做好准备 > 检查辅助工具`。旧版称**完整检查**。需要逐步准备时，在**使用指引式操作**中选择辅助功能动作，经典界面称**Make Accessible**（使 PDF 具有辅助功能）。该动作不适用于动态 XFA 表单和 PDF 包。

2. 在**辅助工具检查器选项**指定页段、报告和规则类别，点**开始检查**。展开右侧的**失败**项。**解释**说明规则，**修复**执行支持的修正。

![失败 → 修复后复查 · 需要手动检查 → 结合上下文判断 · 用户已跳过 → 规则未检查](./assets/accessibility-check.svg)

3. 纯图像内容先用**扫描和 OCR > 在此文件中**识别，再加标签。标题失败时按 `⌘D`（Windows `Ctrl+D`），填**说明 > 标题**并设**初始视图 > 显示 > 文档标题**。

4. 对**需要手动检查**的逻辑顺序与对比度逐项判断。**用户已跳过**表示未检查。修复后用**再次检查**和**打开辅助功能报告**查看结果。自动项通过仍需人工复核。
