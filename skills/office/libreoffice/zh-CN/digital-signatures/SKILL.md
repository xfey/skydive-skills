---
name: libreoffice-digital-signatures
title: "文档与 PDF 数字签名"
description: "签署已保存文档、导出的 PDF 或现有 PDF 文件。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice", "数字签名", "证书", "签署现有的 PDF"]
sources:
  - title: "关于数字签名"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/guide/digital_signatures.html"
  - title: "签署现有的 PDF"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/signexistingpdf.html"
  - title: "PDF Export Digital Signature"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/ref_pdf_export_digital_signature.html"
---

# 文档与 PDF 数字签名

保存文档，打开`文件 > 数字签名 > 数字签名`。签署需要有可用私钥的证书。

1. 选择签署操作，选定证书并确认。签名针对当前保存的版本。

2. 在签名列表中查看有效性与证书信任状态。编辑并保存可能导致先前签名失效或移除。

![文档 · 导出 PDF · 现有 PDF](./assets/digital-signatures.svg)

3. 要签署新 PDF，在**导出为 PDF**的数字签名页选择证书。该操作单独签署 PDF 输出。

4. 已有 PDF 可用`文件 > 数字签名 > 签署现有的 PDF`。Draw 会以只读方式打开以便签署。
