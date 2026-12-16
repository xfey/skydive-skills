---
name: acrobat-javascript-actions
title: "JavaScript 控制台、文档级脚本与事件动作"
description: "检查打开的 PDF，定义共享函数，将脚本绑定到文档或字段事件。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["JavaScript", "调试程序", "控制台", "文档操作"]
sources:
  - title: "添加调试 JavaScript"
    url: "https://helpx.adobe.com/cn/acrobat/using/add-debug-javascript.html"
  - title: "键盘快捷键"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/get-started/preferences-and-settings/keyboard-shortcuts.html"
  - title: "表单字段常规设置"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/customize-form-fields/field-settings.html"
---

# JavaScript 控制台、文档级脚本与事件动作

检查打开的 PDF，定义共享函数，将脚本绑定到文档或字段事件。

1. 用 `⌘J`（Windows `Ctrl+J`）打开`所有工具 > 使用 JavaScript > 调试程序`。不可用时在**首选项 > JavaScript**启用调试程序并重启。在控制台选中 `this.numPages`，按 `⌘Return`（Windows `Ctrl+Enter`）查看当前 PDF 页数。

2. 用**文档级 JavaScript 字符串**添加命名脚本，例如 `function pageTotal() { return this.numPages }`。文档级脚本在 PDF 打开时初始化。控制台表达式只临时执行。

![控制台 → this.numPages · 文档级脚本 → 共享函数 · 鼠标上移 → 调用函数](./assets/javascript-actions.svg)

3. 选**文档操作**，选保存前或打印后等事件并点**编辑**。按钮则用**属性 > 操作 > 鼠标上移 > 运行 JavaScript**，调用 `app.alert(String(pageTotal()))`。

4. 用**所有 JavaScript 字符串**定位脚本，在调试程序断点查看变量。保存后在桌面版 Acrobat 重新打开以触发初始化。浏览器阅读器可能忽略 Acrobat 专用事件。
