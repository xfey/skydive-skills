---
name: wps-office-writer-macro-recorder
title: "录制新宏、保存范围与开发环境"
description: "录制可重复的文字操作，选择兼容的宏环境与保存范围。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 文字", "录制新宏", "JS", "VBA", "当前文档"]
sources:
  - title: "WPS文字录制新宏功能使用指南"
    url: "https://help.wps.cn/c/docs-bjyxz/2104742022862196737"
  - title: "WPS文字切换VB宏/JS宏环境使用指南"
    url: "https://help.wps.cn/c/docs-bjyxz/2104741996777820161"
  - title: "Guide to Using the Record New Macro Feature in WPS Docs for Mac"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2103063654097866753-guide-to-using-the-record-new-macro-feature-in-wps-docs-for-mac"
---

# 录制新宏、保存范围与开发环境

文字中用 `工具 > 开发工具 > 录制新宏`。Mac 和 Windows 都支持 JS 宏，VBA 录制需 Windows 版及 VBA 插件。

1. 名称以字母开头，只用字母、数字和下划线。保存位置可选当前文档或所有文档，决定可调用范围。

2. 确认后执行格式操作，点 **停止录制**。录制中发生的选区变化可能影响回放时的作用位置。

![JS · VBA · 当前文档](./assets/writer-macro-recorder.svg)

3. 打开 **运行宏**，选中已录制名称，点 **编辑** 可查看记录。文档内保存宏时使用支持宏的格式，如 DOCM。

4. Windows 勾选 `文件 > 选项 > 视图 > 默认JS开发环境` 后重启生效。切换编辑器不会将 VBA 自动翻译成 JS。
