---
name: illustrator-threaded-panels
title: "让包装文案跨栏、跨面自动续排"
description: "扣除内间距和栏间距算出栏宽，再将溢出文案串接到包装侧面。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [区域文字, 串接文本, 分栏, 包装排版]
sources:
  - title: "向文本添加行和列"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/design-with-text/add-manage-text/add-rows-and-columns-to-text.html"
  - title: "为文本添加边距并调整首行基线"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/design-with-text/add-manage-text/add-margins-to-text-and-adjust-the-first-baseline.html"
  - title: "在对象之间创建文本串接"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/design-with-text/add-manage-text/create-text-threads-between-objects.html"
---

# 让包装文案跨栏、跨面自动续排

包装背面双栏和侧面单栏可以共用一份配料表，改前半段时后文自动续排。

1. 选宽 **100 mm** 的区域文字框，打开 `文字 > 区域文字选项`，设**内间距 5 mm**，让文案避开折线。
2. 设**列 > 数量 2、间距 4 mm**，取消**固定**。每栏宽 **(100 − 10 − 4) ÷ 2 = 43 mm**，**文本流**选**列**。

![分配文字框的可用宽度，左右各留 5 mm，两栏各 43 mm，中间留 4 mm](./assets/setup.svg)

3. 拉丁大写标题可把**首行基线**设为**大写字母高度**，中文可用**全角字框高度**。相邻面板用一致的偏移设置。
4. 用**文字工具（T）**粘贴文案。出现红色加号后，按 **V** 点输出端口，用载入文本的光标点侧面的空路径。
5. 选 `视图 > 显示文本串接`，点选文字框查看连接。缩窄首框，取消**固定**后栏数仍为二，容不下的文字自动续排到侧面。

![连接两个区域文字框，红色加号表示溢出，串接到包装侧面](./assets/result.svg)
