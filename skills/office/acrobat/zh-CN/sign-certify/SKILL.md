---
name: acrobat-sign-certify
title: "填写并签名、数字签名与认证"
description: "区分电子签名外观、证书签名和限制后续改动的首次认证。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["填写并签名", "数字签名", "认证", "锁定文档"]
sources:
  - title: "填写并签署平面表单"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/fill-sign-forms/flat-forms.html"
  - title: "添加数字签名"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/e-sign-documents/fill-sign-documents/add-digital-sign.html"
  - title: "认证 PDF"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/e-sign-documents/manage-digital-signatures/certify-pdfs.html"
---

# 填写并签名、数字签名与认证

区分电子签名外观、证书签名和限制后续改动的首次认证。

1. 用**电子签名**（经典界面**填写并签名**）填写平面表单，放置键入、绘制或图像签名。仅有签名外观无法用证书验证某个 PDF 版本。

2. 审批签名选`所有工具 > 使用证书 > 数字签名`。拖出矩形，选数字身份证，点**继续**，输入身份证密码并点**签名**，保存签署版本。

![填写并签名 → 放置签名外观 · 数字签名 → 签署当前版本 · 认证 → 限定后续改动](./assets/sign-certify.svg)

3. 后续还要会签时不要勾**签名后锁定文档**。认证未签原件时选**认证（可见签名）**并画框，或选**认证（不可见签名）**仅在面板记录。认证必须先于其他签名。

4. 在**认证后允许的操作**选不允许更改、填写和签名，或再允许添加注释。点**审阅**查看警告并另存。超出允许范围的更改可能使认证失效。
