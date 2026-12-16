---
name: word-linked-text-boxes
title: "文本框链接与溢出方向"
description: "按指定顺序让文字溢出到后续文本框，断开链接时保留源文字。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["创建链接", "断开链接", "文本框", "文字溢出"]
sources:
  - title: "在 Word 中添加、复制或删除文本框 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/add-copy-or-remove-a-text-box-in-word"
  - title: "在 Word 中选择形状或其他对象 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/select-a-shape-or-other-object-in-word"
---

# 文本框链接与溢出方向

已链接的**文本框**共享连续文字。框的尺寸决定从哪里开始流入下一个框。

1. 用`插入 > 文本框 > 绘制文本框`画两个框。文字放在第一框，目标框保持空白，连空格也不要留。固定框高以便文字溢出。

2. 点第一框边缘，选`形状格式 > 创建链接`。指针变成水壶后，点空白目标框内部。Mac 可在**形状格式**的**文本**组中找此命令。

![溢出文字沿链接方向流动](./assets/linked-text-boxes.svg)

3. 选链尾文本框，再链接另一个空框。缩小前框会将文字后推，放大则从后框回收文字。

4. 选源框边缘，点**断开链接**或**断开向前链接**。断点后的文字回到前方，框太小时部分内容会隐藏，可放大框或重新链接。
