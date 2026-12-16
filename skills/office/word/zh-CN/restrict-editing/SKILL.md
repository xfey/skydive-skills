---
name: word-restrict-editing
title: "限制编辑、例外项与保护表单"
description: "限定可修改的区域或表单域，区分 Windows 例外项与 Mac 文档保护模式。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["限制编辑", "例外项", "只读", "保护表单"]
sources:
  - title: "允许对受保护的Word文档的一部分进行更改 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/allow-changes-to-parts-of-a-protected-word-document"
  - title: "在 Word 中创建用户可以填写或打印的表单 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/create-a-form-in-word-that-users-can-complete-or-print"
---

# 限制编辑、例外项与保护表单

Windows **限制编辑**可配合全文编辑规则设置局部可编辑区域。Mac 通过不同命令提供文档保护和表单保护。

1. Mac 打开`审阅 > 保护 > 保护文档`。按需选择修订、批注、只读或窗体保护。旧式窗体域可用`开发工具 > 保护窗体`。

2. Windows 用`审阅 > 限制编辑`。**格式设置限制**限定可用样式，**编辑限制**规定允许的操作。要开放局部编辑，选**不允许任何更改（只读）**。

![只读文档中开放一段文字](./assets/restrict-editing.svg)

3. 选取可编辑范围，在**例外项**勾选**每个人**或指定组。分别处理不连续范围。请在 Windows 配置此例外列表。**填写窗体**则限定在窗体域输入。

4. 点**是，启动强制保护**，可另设密码。**停止保护**可重新开放设置，若曾设密码需输入该密码。
