---
name: wps-office-pdf-permissions
title: "打开密码、编辑权限与证书加密"
description: "分别设置 PDF 打开条件与打开后允许的操作。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS PDF", "文档加密", "打开密码", "编辑密码", "证书加密"]
sources:
  - title: "WPS PDF文档加密功能使用指南"
    url: "https://help.wps.cn/c/pdf-pzybh/2080534311748259842"
  - title: "WPS PDF证书加密功能使用指南"
    url: "https://help.wps.cn/c/pdf-pzybh/2080534318228459522"
  - title: "Guide to Using Document Encryption in WPS PDF for Mac"
    url: "https://help.wps.com/c/wps-pdf-annotation-protection/2082274403880873985-guide-to-using-document-encryption-in-wps-pdf-for-mac"
---

# 打开密码、编辑权限与证书加密

在 Mac 或 Windows 的 WPS PDF 打开 `保护 > 文档加密`。加密框分别提供打开密码和编辑及页面提取密码。

1. **设置打开密码** 用于限制阅读。该栏要求 6 至 128 位，区分大小写。

2. 勾选 **设置编辑及页面提取密码** 后逐项设置打印、复制、注释、插入和删除页、填写表单等权限。

![打开密码 · 编辑密码 · 证书加密](./assets/pdf-permissions.svg)

3. 确认后保存。更改或取消时用相应密码打开，回到同一对话框调整。仅设编辑密码仍可能允许阅读。

4. Windows 的 **保护 > 证书加密** 可按指定证书限制访问。证书签名另用于验证文档完整性。
