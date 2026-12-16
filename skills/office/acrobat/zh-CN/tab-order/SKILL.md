---
name: acrobat-tab-order
title: "字段跳位顺序与页面结构"
description: "在按行、按列、按标签和手动指定的键盘导览之间切换。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["跳位顺序", "显示跳位编号", "文档结构"]
sources:
  - title: "设置表单域导览"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/customize-form-fields/set-navigation.html"
  - title: "PDF 中的页面缩略图和书签"
    url: "https://helpx.adobe.com/cn/acrobat/using/page-thumbnails-bookmarks-pdfs.html"
---

# 字段跳位顺序与页面结构

在按行、按列、按标签和手动指定的键盘导览之间切换。

1. 选`所有工具 > 准备表单`。在**字段**中选**排序依据 > 跳位顺序**，再选**选项 > 显示跳位编号**。页上数字显示焦点移动顺序。

2. **按行跳位**走完一行再向下，**按列跳位**先走完一列。字段边界错位可能把控件排到下一行。

![按行 → A → B → C → D · 按列 → A → C → B → D · 手动 → A → D → B → C](./assets/tab-order.svg)

3. 选**手动跳位**，在字段列表中拖动同一页的条目，改变键盘顺序而保持矩形位置。标签已体现正确顺序时选**按结构跳位**。

4. 在加标签页面的缩略图检查**页面属性 > 跳位顺序 > 使用文档结构**。点**预览**，用 `Tab` 和 `Shift+Tab` 正反向移动。跳位顺序与计算顺序独立。
