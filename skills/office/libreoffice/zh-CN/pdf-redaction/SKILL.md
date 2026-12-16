---
name: libreoffice-pdf-redaction
title: "遮盖保密内容与最终 PDF 输出"
description: "标记文字或区域，区分预览与最终像素化遮盖。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice PDF", "遮盖保密内容", "自动遮盖保密内容", "PDF"]
sources:
  - title: "Redaction"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/guide/redaction.html"
  - title: "Automatic Redaction"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/guide/auto_redact.html"
---

# 遮盖保密内容与最终 PDF 输出

选择`工具 > 遮盖保密内容`。LibreOffice 将当前文档转入 Draw 标记，源文件保持原样。

1. 用矩形或手划遮盖工具覆盖内容。编辑阶段标记为半透明，便于检查覆盖范围。

2. 重复文字可用`工具 > 自动遮盖保密内容`。添加文字、正则表达式或内置模式作为目标，检查生成的标记。

![标记 · 审阅 · 最终 PDF](./assets/pdf-redaction.svg)

3. 预览 PDF 与可编辑绘图副本仍含敏感内容。普通实心矩形也会保留下方对象。

4. 在遮盖工具栏选择**遮盖保密内容 (涂黑) 后导出 PDF**或涂白版本。最终导出会将带不透明遮盖的页面转为像素图像。
