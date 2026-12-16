---
name: word-paragraph-pagination
title: "段落换行和分页与孤行控制"
description: "区分行、段落和相邻段落的分页约束，定位页末大块空白的原因。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["与下段同页", "段中不分页", "孤行控制", "段前分页"]
sources:
  - title: "在 Word 中使用换行和分页设置 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/line-and-page-breaks"
  - title: "Word 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/word/keyboard-shortcuts-in-word"
  - title: "调整缩进和间距 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/adjust-indents-and-spacing"
---

# 段落换行和分页与孤行控制

Word 同时执行已启用的分页规则。连续多段互相绑定会在页末留下大片空白。

1. 打开`格式 > 段落 > 换行和分页`（Windows 从`开始 > 段落`右下角启动）。也可通过**修改样式 > 格式**为整类段落设置。

2. **孤行控制**避免段首或段尾仅一行单独留在一页。**段中不分页**会把能在一页容纳的整段移到同一页。

![分页点与保留范围](./assets/paragraph-pagination.svg)

3. 为标题或表上方的题注勾选**与下段同页**。一组段落的末段应取消该项，让绑定到此为止。

4. 给最高级标题样式勾选**段前分页**，每章就会自动另起一页。打开 ¶ 删除多余的手动分页符以免出现空页。
