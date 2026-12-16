---
name: acrobat-text-reflow
title: "文本框重排与替补字体"
description: "调整框内换行，分辨嵌入字体与已安装字体，设置编辑默认值。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["编辑 PDF", "文本框", "替补字体", "嵌入字体"]
sources:
  - title: "更改、替换或删除文本"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/edit-text-in-pdfs/modify-text.html"
  - title: "调整文本框"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/edit-text-in-pdfs/adjust-text-boxes.html"
  - title: "设置默认字体"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/edit-text-in-pdfs/set-default-font.html"
---

# 文本框重排与替补字体

调整框内换行，分辨嵌入字体与已安装字体，设置编辑默认值。

1. 选`编辑 > 文本`，点已有轮廓内部，拖选字符进行替换。点框外会新建独立文字块。经典界面从`工具 > 编辑 PDF`进入。

2. 拖侧边手柄会在框内按原字号重新换行。拖边框可移动整块。后续文本框和页面不会自动让位，增行后可能覆盖下方文字。

![宽文本框 → 甲乙丙丁  戊己庚辛 · 窄文本框 → 甲乙丙丁 / 戊己庚辛 · 字号保持不变 → 12 pt → 12 pt](./assets/text-reflow.svg)

3. 按 `⌘D`（Windows `Ctrl+D`）看**字体**中的嵌入状态。要用原字体增补字符，需在本机安装该字体。只有嵌入副本时，原字体仅能改字号或颜色。

4. 打开`Acrobat > 首选项`（Windows `菜单 > 首选项`）的**内容编辑**。**用于编辑的替补字体**控制字体替换，**添加文本的默认字体**另管新文本框。
