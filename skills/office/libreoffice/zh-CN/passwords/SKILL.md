---
name: libreoffice-passwords
title: "打开密码、只读模式与 PDF 权限"
description: "区分文档加密、只读偏好及 PDF 权限限制。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice", "加密", "只读", "PDF 权限"]
sources:
  - title: "保护 LibreOffice 中的内容"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/guide/protection.html"
  - title: "安全性"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/01100600.html"
  - title: "PDF Export Security"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/ref_pdf_export_security.html"
---

# 打开密码、只读模式与 PDF 权限

用`文件 > 另存为`选择 OpenDocument 格式，勾选**使用密码保存**。

1. 输入并确认打开密码以加密文档内容。重新打开文件需要该密码。

2. 要另存未加密副本，先用密码打开文档，再在另存为时取消密码选项。

![ODF 密码 · 只读 · PDF 权限](./assets/passwords.svg)

3. `文件 > 属性 > 安全 > 以只读方式打开`可减少误改。读者仍能查看内容并保存副本。

4. 普通 PDF 导出使用`安全 > 设置密码`。打开密码与权限密码相互独立。打印和编辑限制依赖阅读器支持。
