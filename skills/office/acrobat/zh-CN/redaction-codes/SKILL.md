---
name: acrobat-redaction-codes
title: "密文属性、叠加文本与代码集"
description: "分别设置最终填充和待应用标记外观，用代码统一标注移除理由。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["密文代码", "叠加文本", "设置属性"]
sources:
  - title: "在 Acrobat Pro 中更改密文外观"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/redact-pdfs/redaction-appearance.html"
  - title: "Acrobat Pro 中的文本遮盖属性"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/redact-pdfs/text-redaction-properties.html"
  - title: "在 Acrobat Pro 中创建密文代码和代码集"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/redact-pdfs/create-codes.html"
---

# 密文属性、叠加文本与代码集

分别设置最终填充和待应用标记外观，用代码统一标注移除理由。

1. 打开`所有工具 > 将 PDF 标记为密文 > 设置属性`。**自定义密文标记外观**控制待应用轮廓、填充和不透明度。**密文区域填充颜色**决定应用后的外观。

2. 启用**使用叠加文本 > 自定文本**填写理由。选择有反差的字体颜色，小框可选**自动调整文本大小以适合密文区域**。大区域可用**重复覆盖文本**平铺文字。

![待应用标记 → 轮廓与底色 · 应用后区域 → 实色填充 · 叠加文本 → 代码 A1](./assets/redaction-codes.svg)

3. 复用理由选**密文代码 > 编辑代码 > 添加代码集**。命名并添加代码项。右键待应用标记，在代码集中选择条目，勾号表示已分配。

4. 按实际尺寸查看标记。**无颜色**使移除后的区域透明。叠加文字或彩色注释本身无法移除内容。点**应用 > 继续**并保存处理后的 PDF。
