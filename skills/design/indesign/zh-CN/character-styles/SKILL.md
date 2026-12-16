---
name: indesign-character-styles
title: "字符样式与局部格式"
description: "定义可复用的字符属性，让其余格式跟随所在段落。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["字符样式", "样式优先选项", "断开与样式的链接"]
sources:
  - title: "创建和编辑文本样式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/text-styles/create-and-edit-text-styles.html"
  - title: "覆盖文本样式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/text-styles/override-text-styles.html"
  - title: "断开文本与其样式之间的链接"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/text-styles/break-links-to-text-styles.html"
---

# 字符样式与局部格式

字符样式作用于一段文字。未指定的属性继续由段落控制。

1. **定义**　取消文字选择，在 `窗口 > 样式 > 字符样式` 面板中新建字符样式。基于 [无]，只指定需要的字形样式或颜色。

2. **查看范围**　在常规中查看样式设置。明确指定 12 pt 后，20 pt 标题中的选字也会变成 12 pt。清空字号栏可让各段自行决定字号。

![仅指定颜色 · 字号随段落变化 · 指定颜色和字号 · 两段中的选字均固定为 12 pt](./assets/character-styles.svg)

3. **应用**　选中文字后单击样式。手动应用第二种字符样式会替换第一种。要组合两种属性，可基于第一种样式新建变体，再增加属性。

4. **移除或固定**　选择 [无] 可移除指定的字符样式。**断开与样式的链接**将外观保留为局部格式，以后编辑原样式不再影响这段文字。
