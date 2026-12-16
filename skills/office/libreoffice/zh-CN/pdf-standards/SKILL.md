---
name: libreoffice-pdf-standards
title: "PDF/A、加标签的 PDF 与 PDF/UA"
description: "选择归档规范并导出无障碍文档结构。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice PDF", "PDF/A", "加标签的 PDF", "PDF/UA"]
sources:
  - title: "PDF Export General"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/ref_pdf_export_general.html"
  - title: "Universal Accessibility (PDF Export)"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/ref_pdf_export_universal_accessibility.html"
  - title: "Accessibility Check"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/01/accessibility_check.html"
---

# PDF/A、加标签的 PDF 与 PDF/UA

在 Writer 选择`工具 > 检查无障碍辅助要求`，定位缺少替代文本或标题跳级等问题。

1. 选择`文件 > 导出为 > 导出为 PDF`。长期保存时在 PDF 版本中指定所需 PDF/A 规范。

2. PDF/A 要求内嵌字体信息且禁止加密。需要打开密码时应选择普通 PDF 版本。

![PDF/A · 加标签的 PDF · PDF/UA](./assets/pdf-standards.svg)

3. **加标签的 PDF**会为标题、段落等元素添加结构信息。源样式和阅读顺序决定这些信息是否有用。

4. **全方位无障碍 (PDF/UA)** 自动启用标签。根据导出警告修正文档语言、替代文本及导航结构。
