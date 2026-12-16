---
name: acrobat-ocr-suspects
title: "更正识别的文本与疑似错误"
description: "逐一对照扫描字样与识别结果，修复隐藏文本中的错词。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["更正识别的文本", "OCR", "识别为"]
sources:
  - title: "修复扫描 PDF 中的文本问题"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/scan-documents-to-pdfs/fix-scanned-text.html"
  - title: "识别扫描文档中的文本"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/scan-documents-to-pdfs/recognize-text.html"
---

# 更正识别的文本与疑似错误

逐一对照扫描字样与识别结果，修复隐藏文本中的错词。

1. 识别后选`所有工具 > 扫描和 OCR > 更正识别的文本`。启用**审阅识别的文本**，方框标出不确定的词。纯图像页须先执行**在此文件中 > 识别文本**。

2. 点方框里的词，把原图与**识别为**对照。检查字母 O 和数字零、断开的连字及小数点，只改字段中的错误字符。

![扫描图像 → 10.00 · 识别为 → 1O.OO · 接受 → 10.00](./assets/ocr-suspects.svg)

3. 即使建议正确也点**接受**继续。可搜索图像的可见笔迹在更正后可能完全一样。

4. 审阅完点**取消**关闭对话框并保存。按 `⌘F`（Windows `Ctrl+F`）检索更正后的字符串或复制为文字。未标出的词也可能存在误识别。
