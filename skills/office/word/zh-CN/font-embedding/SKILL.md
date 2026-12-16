---
name: word-font-embedding
title: "嵌入字体与可编辑字符范围"
description: "在整套字体和已用字符之间选择，识别嵌入权限与字体替换限制。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["嵌入字体", "字符子集", "OpenType", "TrueType"]
sources:
  - title: "嵌入自定义字体的好处 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/fonts/benefits-of-embedding-custom-fonts"
  - title: "在 Office 桌面应用中保存或转换为 PDF 或 XPS | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/collab-files/save-or-convert-to-pdf-or-xps-in-office-desktop-apps"
---

# 嵌入字体与可编辑字符范围

嵌入会在 Word 文档中保存允许分发的字体数据。若新增字符超出已嵌入的子集，仍可能发生字体替换。

1. Microsoft 365 Mac 版选`Word > 设置 > 保存 > 字体嵌入`。Windows 选`文件 > 选项 > 保存 > 共享此文档时保留保真度`，指定目标文档。

2. 勾选**将字体嵌入文件**。若有**仅嵌入文档中使用的字符**，启用可减小体积，对大型中文字体尤其明显。需继续用同一字体补字时取消此项。

![共享后的字形可用范围](./assets/font-embedding.svg)

3. Windows 的**不嵌入常用系统字体**依赖接收端有相应字体。若字体未嵌入，在 macOS 字体册或 Windows 字体详细信息中检查嵌入权限。

4. 保存为 `.docx`。OpenType 和 TrueType 可有禁止嵌入、仅预览打印或允许编辑等权限。PDF 导出另行处理字体，尤其是 Mac 联机转换服务。
