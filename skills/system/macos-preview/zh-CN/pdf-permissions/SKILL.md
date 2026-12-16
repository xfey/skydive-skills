---
name: macos-preview-pdf-permissions
title: "打开密码与所有者权限"
description: "控制谁能阅读 PDF，以及哪些操作需要所有者密码。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["需要密码才能打开文稿", "所有者密码", "编辑权限"]
sources:
  - title: "给 PDF 添加密码保护 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw587dd90f/mac"
  - title: "查看 PDF 和图像的相关信息 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw9c94f0a4/mac"
  - title: "如果不能选择或拷贝 PDF 中的文本 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1499/mac"
---

# 打开密码与所有者权限

控制谁能阅读 PDF，以及哪些操作需要所有者密码。

1. `文件 > 导出` → **PDF** → **权限**，输入新名称即可创建受保护副本。用`文件 > 编辑权限`修改现有 PDF。

2. 勾选**需要密码才能打开文稿**，输入两次密码。未勾选时读者无需输入打开密码即可阅读。

3. 勾选表示无需所有者密码即可操作，取消勾选则需要该密码。分别设定打印与拷贝权限。

![打开 · 输入密码  /  勾选 · 允许操作  /  取消勾选 · 需所有者密码](./assets/diagram.svg)

4. 区分添加注解或填写表单、插入删除或旋转页面，以及更改已有内容。按可用选项分别授权。

5. 输入并确认**所有者密码**。若读者仅需打开 PDF，请设置不同的所有者密码。点按**应用**，导出时再点按**保存**。

6. 重新打开后更改生效。用 `⌘I` → **加密检查器**查看权限。限制取决于阅读器的支持情况，无法遮盖可见文字。
