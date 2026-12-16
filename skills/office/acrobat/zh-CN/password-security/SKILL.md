---
name: acrobat-password-security
title: "文档打开密码、权限与 AES 兼容性"
description: "限制文档打开权限，并细分更改、复制和打印操作。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["使用密码加密", "权限", "AES-256"]
sources:
  - title: "使用密码加密 PDF"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/protect-with-passwords/encrypt-pdfs-with-password.html"
  - title: "限制打印、编辑和复制 PDF"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/protect-with-passwords/restrict-printing-editing-and-copying-pdfs.html"
  - title: "使用密码安全策略保护 PDF"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/security-policies/create-password-policy.html"
---

# 文档打开密码、权限与 AES 兼容性

限制文档打开权限，并细分更改、复制和打印操作。

1. 在`所有工具 > 保护 PDF > 高级选项 > 使用密码加密`确认更改安全性。启用**输入密码以打开文档**，设置**文档打开密码**限制阅读。

2. 在**权限**中启用**限制编辑和打印文档**，另设不同的**更改权限密码**。只设权限密码时打开无需密码，限制由阅读器执行。

![文档打开密码 → 阅读权限 · 权限密码 → 打印、编辑与复制 · Acrobat X 及以上 → AES-256](./assets/password-security.svg)

3. **允许打印**选无、低分辨率或高分辨率。**允许更改**可只开放填写表单字段和签名，限制页面编辑。可用时分别设置复制和屏幕阅读器访问权限。

4. **兼容性**中 Acrobat X 及更高版本使用 256 位 AES，Acrobat 7 及更高版本使用 128 位 AES。排除加密的元数据仍可读取。确认密码并保存后加密生效。
