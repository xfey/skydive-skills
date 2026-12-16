---
name: acrobat-sanitize
title: "清理文档与移除隐藏信息"
description: "移除隐藏图层、元数据、附件和裁剪或删除后残留的内容。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["清理文档", "隐藏信息", "元数据"]
sources:
  - title: "在 Acrobat Pro 中清理 PDF"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/redact-pdfs/sanitize.html"
  - title: "可标记为密文的数据类型"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/redact-pdfs/redactable-data.html"
  - title: "在 Acrobat Pro 中将敏感内容标记为密文"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/redact-pdfs/redact.html"
---

# 清理文档与移除隐藏信息

移除隐藏图层、元数据、附件和裁剪或删除后残留的内容。

1. 选`所有工具 > 将 PDF 标记为密文 > 清理文档`。可见敏感内容先用**将文本和图像标记为密文 > 应用**。应用对话框中也可打开清理开关，一并保存。

2. 选**全部移除**一次清除检测到的隐藏数据。仍有用的注释和附件也可能移除，另存副本可保留工作版本。

![可见内容 → 标记密文并应用 · 隐藏信息 → 选择类别 · 清理后的 PDF → 另存副本](./assets/sanitize.svg)

3. 选**选择性移除**打开**隐藏信息**面板，对应经典界面的**移除隐藏信息**流程。展开元数据、隐藏文本、图层以及已删除或裁剪的内容等结果。

4. 勾选类别，点**移除**，确认后保存。重新打开保存的 PDF 再扫描一次。需单独查看保留的附件，附件也可能带有元数据或历史版本。
