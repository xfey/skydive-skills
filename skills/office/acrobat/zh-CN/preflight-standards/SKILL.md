---
name: acrobat-preflight-standards
title: "使用印前检查验证 PDF/X 与 PDF/A"
description: "指定符合性级别，定位失败对象，区分分析与转换。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["印前检查", "PDF/X-1a", "PDF/X-4", "PDF/A-1b", "PDF/A-2b"]
sources:
  - title: "印前检查配置文件 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/preflight-profiles-acrobat-pro.html"
  - title: "查看印前检查结果、对象和资源 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/viewing-preflight-results-objects-resources.html"
  - title: "使用 Acrobat Pro 让 PDF 做好打印准备"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/print-documents/set-up-and-print-pdfs/print-ready.html"
---

# 使用印前检查验证 PDF/X 与 PDF/A

指定符合性级别，定位失败对象，区分分析与转换。

1. 选`所有工具 > 使用印刷生产 > 印前检查 > 配置文件`。搜索确切标准并选验证配置文件。若仅见**基本功能**则切换库。**分析**检查文件而不应用修正。实心灰色扳手表示该配置包含修正。

2. 印刷交付时，**PDF/X-1a** 使用 CMYK、灰度或专色，并要求拼合透明度。**PDF/X-4** 允许受色彩管理的 RGB 和实时透明度。核对输出方法是否符合目标印刷条件。

![PDF/X-1a → CMYK 与专色 · PDF/X-4 → 实时透明度 · PDF/A-1b · 2b → 保持视觉外观](./assets/preflight-standards.svg)

3. 归档的 **PDF/A-1b** 和 **PDF/A-2b** 强调视觉重现。两者都要求嵌入渲染文本所需的字体并禁止加密。第 2 部分允许透明度。b 级不保证逻辑阅读顺序。

4. 展开**结果**，区分错误与警告。双击实例高亮定位，**在快照中显示**可单独查看对象。转换时对副本运行相应的转换配置文件，之后按原目标再次验证。
