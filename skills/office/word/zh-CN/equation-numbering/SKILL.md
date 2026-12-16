---
name: word-equation-numbering
title: "公式居中与 SEQ 编号右对齐"
description: "让公式居中、编号靠右，保留可更新且可交叉引用的序号。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["公式编号", "SEQ 域", "居中制表位", "右对齐制表位"]
sources:
  - title: "Word 中使用 UnicodeMath 和 LaTeX 的线性格式公式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/linear-format-equations-using-unicodemath-and-latex-in-word"
  - title: "在 Word 中插入或添加制表位 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/insert-or-add-tab-stops"
  - title: "域代码：Seq (Sequence) 字段 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/field-codes-seq-sequence-field"
---

# 公式居中与 SEQ 编号右对齐

用两个**制表位**分别控制公式中心和编号右端，**SEQ 域**负责连续编号。

1. 使用无缩进、左对齐段落。打开`格式 > 制表位`（Windows `开始 > 段落 > 制表位`）。版心宽 16 厘米时，8 厘米设**居中**、16 厘米设**右对齐**，均无前导符。

2. 按 Tab，用`插入 > 公式`输入行内公式，按向右键退出公式区，再按 Tab 到编号位置。

![16 厘米版心内的两个制表位](./assets/equation-numbering.svg)

3. 键入圆括号，在中间按 `⌘F9`（`Ctrl+F9`）插入 `{ SEQ Eq \* ARABIC }`，按 `F9`。复制整段用于后续公式，再选中各序号域更新。

4. 用`插入 > 书签`标记编号，通过**交叉引用**引用书签文字。高大的独立公式可放进无框线三列表格，左右列等宽，中列保持居中。
