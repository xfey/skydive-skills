---
name: word-spacing-grid
title: "行距、缩进与文档网格对齐"
description: "区分段间距、行距与节网格的约束，排查行高不一致的问题。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["行距", "固定值", "对齐到网格", "悬挂缩进"]
sources:
  - title: "调整缩进和间距 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/adjust-indents-and-spacing"
  - title: "Word 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/word/keyboard-shortcuts-in-word"
---

# 行距、缩进与文档网格对齐

**缩进和间距**控制段落版心和行距。当前节的文档网格可能改变实际行距。

1. 打开`格式 > 段落`（Windows 点`开始 > 段落`启动器）。**特殊格式 > 首行缩进**移动第一行，**悬挂缩进**移动后续行，也可按 `⌘T`（`Ctrl+T`）。

2. 用**段前、段后**控制段间空白。**相同样式的段落间不添加空格**则消除相邻同样式段落的间距。

![行内对象较高时的行距](./assets/spacing-grid.svg)

3. **多倍行距**以字体单倍行距为基准。**最小值**允许大字或嵌入式公式撑高行，**固定值**按磅锁定行高，过高的内容可能被截断。

4. 启用东亚排版后，取消**如果定义了文档网格，则对齐到网格**，段落即可独立设行距。Windows 从`布局 > 页面设置 > 文档网格`设节的行跨度。Mac 上相关选项取决于东亚语言支持。
