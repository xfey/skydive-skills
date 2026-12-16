---
name: word-template-organizer
title: "Word 模板、Normal.dotm 与样式管理器"
description: "区分基于模板新建文档与编辑模板，按名称在文件间复制样式。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["DOTX", "Normal.dotm", "管理器", "模板和加载项"]
sources:
  - title: "创建新模板 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/save-a-word-document-as-a-template"
  - title: "Understanding Styles in Microsoft Word - A Tutorial in the Intermediate Users Guide to Microsoft Word"
    url: "https://www.addbalance.com/usersguide/styles.htm"
---

# Word 模板、Normal.dotm 与样式管理器

`.dotx` 是不含宏的文档模板，`.dotm` 可保存宏。**Normal.dotm** 为当前用户提供空白文档默认设置。

1. 用`文件 > 另存为模板`（Windows `文件 > 另存为 > Word 模板`）。从**根据模板新建**或**新建 > 个人**创建文档。要修改模板本身，用**文件 > 打开**打开模板。

2. Mac 打开`工具 > 模板和加载项 > 管理器`。Windows 点`开始 > 样式`启动器，再选`管理样式 > 导入/导出`。

![模板操作与写入目标](./assets/template-organizer.svg)

3. 在**样式**页任一侧先点**关闭文件**再点**打开文件**，可换掉默认的 Normal.dotm 目标。选中源样式，按**复制**箭头的方向传递，同时复制所依赖的自定义基准样式。

4. 复制同名定义可能改变已有段落外观。**模板和加载项**中的**自动更新文档样式**会在打开时重新导入模板样式。仅复制一次时保持关闭。
