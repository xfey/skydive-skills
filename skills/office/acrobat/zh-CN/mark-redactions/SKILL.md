---
name: acrobat-mark-redactions
title: "按区域、词语或模式标记密文"
description: "区分可撤销标记与永久移除，明确模式搜索的适用范围。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["将 PDF 标记为密文", "查找文本并标记密文", "模式", "应用"]
sources:
  - title: "在 Acrobat Pro 中将敏感内容标记为密文"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/redact-pdfs/redact.html"
  - title: "在 Acrobat Pro 中搜索文本并将文本标记为密文"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/redact-pdfs/redact-text.html"
  - title: "将 PDF 中的图像标记为密文"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/protect-documents/redact-pdfs/redact-images.html"
---

# 按区域、词语或模式标记密文

区分可撤销标记与永久移除，明确模式搜索的适用范围。

1. 选`所有工具 > 将 PDF 标记为密文 > 将文本和图像标记为密文`。拖选文字、框住局部区域或双击整张图像。经典界面的**标记为密文**工具在这一步添加标记。应用前可删除误标。

2. 可检索内容用**查找文本并标记密文**。选单个短语、多个词或**模式**中的预设格式。这里没有通用正则表达式输入框，把正则式填到短语框会按搜索文字处理。

![搜索结果 → 4 处匹配 · 标记勾选项 → 选中 3 处 · 应用 → 移除 3 处](./assets/mark-redactions.svg)

3. 指定当前 PDF 或文件夹，点**搜索并移除文本**。勾选命中项，在**密文标记选项**选整词或部分字符，点**将选中的结果标记为密文**。图中未识别的文字可能漏检。

4. 返回工具点**应用**。需要移除隐藏数据时打开清理开关，点**继续**并另存。待应用标记下的内容仍可恢复。重新搜索保存的副本并单独查看图像区域。
