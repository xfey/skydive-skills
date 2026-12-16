---
name: libreoffice-macro-organizer
title: "Basic 程序库与 Python 脚本"
description: "定位文档宏和用户宏，区分两种宏管理界面。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice", "管理宏", "Basic", "Python"]
sources:
  - title: "管理宏"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/06130200.html"
  - title: "Basic Organizer"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/06130300.html"
  - title: "编辑 LibreOffice 脚本"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/guide/scripting.html"
---

# Basic 程序库与 Python 脚本

打开`工具 > 宏 > 管理宏`，选择 **Basic** 或 **Python**。

1. **我的宏**保存在用户配置中。文档内的宏会随支持宏的文件格式（如 ODF）一起保存。

2. 在 Basic 中依次展开程序库和模块，选择过程。**编辑**打开开发环境。管理器可管理模块、对话框和程序库的导入导出。

![容器 · Basic · Python](./assets/macro-organizer.svg)

3. 在 Python 中展开脚本选择可调用的函数。内置对话框用于运行脚本，用外部编辑器修改 `.py` 源文件。

4. 要用快捷键调用已有宏，在`工具 > 自定义 > 键盘`中找到该宏，指定空闲组合键。
