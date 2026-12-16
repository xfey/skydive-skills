---
name: libreoffice-macro-security
title: "宏安全性与可信位置"
description: "区分签名信任、目录信任和打开文档时的提示。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice", "宏安全性", "受信任来源", "证书"]
sources:
  - title: "安全性"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/optionen/01030300.html"
  - title: "安全性级别"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/optionen/macrosecurity_sl.html"
---

# 宏安全性与可信位置

打开`LibreOffice > 偏好设置`（Windows/Linux 为`工具 > 选项`），进入`LibreOffice > 安全 > 宏安全性`。

1. **非常高**只允许来自可信任文件位置的宏运行。仅有签名不能突破此限制。

2. **高**允许已签名的宏与来自可信任位置的宏。**中**会对非可信任来源要求确认。**低**无需确认即可执行宏。

![非常高 · 高 · 中](./assets/macro-security.svg)

3. 在**受信任来源**页分别管理证书和目录。目录信任也适用于在此位置打开的其他文档。

4. 关闭并重新打开文件后新级别才会生效。当前已打开的文档仍沿用原设置。
