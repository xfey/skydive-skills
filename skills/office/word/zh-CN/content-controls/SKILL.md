---
name: word-content-controls
title: "开发工具、内容控件与列表选项"
description: "设置内容控件属性，区分 Windows 新式控件与 Mac 窗体域。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["开发工具", "内容控件", "设计模式", "组合框"]
sources:
  - title: "在 Word 中创建用户可以填写或打印的表单 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/create-a-form-in-word-that-users-can-complete-or-print"
  - title: "创建新模板 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/save-a-word-document-as-a-template"
---

# 开发工具、内容控件与列表选项

**内容控件**划定结构化输入区域。Mac 版 Word 的表单制作工具比 Windows 少。

1. 在`Word > 设置 > 功能区和工具栏`（Windows `文件 > 选项 > 自定义功能区 > 主选项卡`）勾选**开发工具**。Mac 提供**文本框**、**复选框**、**组合框**等窗体域及其**选项**。

2. Windows 在`开发工具 > 控件`选**格式文本内容控件**允许多种格式，或选**纯文本内容控件**简化输入。**下拉列表**仅允许已有选项，**组合框**还允许手输。

![Windows 内容控件的输入规则](./assets/content-controls.svg)

3. 点**属性**设标题、标记、日期显示格式，或**添加**列表项。启用**设计模式**改写占位文字，再退出以恢复正常填写。

4. **无法删除内容控件**保留容器，**无法编辑内容**锁住已有值。完整的内容控件制作与列表维护宜在 Windows 完成，再另存为 `.dotx`。
