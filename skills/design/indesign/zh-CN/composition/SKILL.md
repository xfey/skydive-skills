---
name: indesign-composition
title: "段落书写器与两端对齐限值"
description: "协调断行、单词间距、字母间距、字形缩放与连字符限制。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["Adobe 段落书写器", "单行书写器", "两端对齐", "字形缩放"]
sources:
  - title: "设置文本排版"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/composition-and-text-wrapping/set-text-composition.html"
  - title: "调整文本间距"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/adjust-text-spacing.html"
  - title: "控制字形缩放"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/control-glyphing-scaling.html"
  - title: "控制连字符和单词断开"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/composition-and-text-wrapping/control-hyphenation-and-word-breaks.html"
---

# 段落书写器与两端对齐限值

书写器依据段落允许的间距范围选择换行点。

1. **排版**　在 `文字 > 段落` 面板菜单选 **Adobe 段落书写器**，统筹整段断行。修改末尾单词可能影响前几行。**Adobe 单行书写器**逐行决定断点。

2. **两端对齐**　应用两端对齐后，在面板菜单打开**两端对齐**，设置最小值、期望值和最大值。正常单词间距为 100%，附加字母间距为 0%。放宽范围可增加断行方案。

![单行书写器 · 逐行决定断点 · 段落书写器 · 统筹多行分配断点](./assets/composition.svg)

3. **字形缩放**　设为 100/100/100 可保持原宽，97/100/103 允许宽度上下浮动 3%。此项同时改变字形和行长。

4. **断字**　在连字选项中限制连续连字符数和断点前后最少字符数。启用 `首选项 > 排版 > H&J 违规`，定位间距超限的行。
