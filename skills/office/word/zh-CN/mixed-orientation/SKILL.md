---
name: word-mixed-orientation
title: "纵横混排与独立页眉页码"
description: "只让指定范围横排，同时控制前后两处分节的页眉链接和页码连续性。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["纸张方向", "横向", "本节", "页面设置"]
sources:
  - title: "将页面方向更改为横向或纵向 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/change-page-orientation-to-landscape-or-portrait"
  - title: "使用分节符更改 Word 文档某一部分中的布局或格式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/use-section-breaks-to-change-the-layout-or-formatting-in-one-section-of-your-word-document"
  - title: "链接到上一个 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/link-to-previous"
---

# 纵横混排与独立页眉页码

**纸张方向**按节保存。要在纵向页面中插入横向内容，需要在其前后划分节。

1. 在目标区域前后各插入一次`布局 > 分隔符 > 分节符 > 下一页`。打开 ¶，区分分节符和普通分页符。

2. 点入中间节，选`布局 > 纸张方向 > 横向`。在页面设置对话框把**应用于**设为**本节**。Mac 可在`格式 > 文档`中指定范围。

![两个“下一页”分节符隔开横向页](./assets/mixed-orientation.svg)

3. 也可先选完整段落，在页面设置中选横向并应用于**所选文字**，由 Word 自动分节，无需再手动插入一对分节符。

4. 要改宽页页眉，先在第 3、2 节的对应页眉分别关闭**链接到前一节**。若页码要连续，两节均用**设置页码格式 > 续前节**。
