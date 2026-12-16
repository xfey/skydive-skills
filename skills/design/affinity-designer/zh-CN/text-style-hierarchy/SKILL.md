---
name: affinity-designer-text-style-hierarchy
title: "段落、字符与组样式"
description: "建立继承关系，并为连续段落依次应用预设样式。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["组", "段落", "字符", "文本样式", "下一个样式"]
sources:
  - title: "Affinity Designer 2 · 文本样式面板"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Panels/textStylesPanel.html"
  - title: "Affinity Designer 2 · 创建和管理文本样式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Text/textStyles_create.html"
  - title: "Affinity Designer 2 · 文本样式类型"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Text/textStyles_types.html"
---

# 段落、字符与组样式

建立继承关系，并为连续段落依次应用预设样式。

1. 打开**窗口 > 文本 > 文本样式**。在已设置格式的段落中放置光标，单击**创建段落样式**。选中需要独立格式的文字后用**创建字符样式**。

2. 用**创建组样式**定义共用属性。组样式用于继承，不能直接应用到文字。将子样式的**基于**设为该组，仅覆盖有差异的属性。

![段落、字符与组样式 · 组 · 段落 · 字符](./assets/controls.svg)

3. 在面板菜单开启**显示层次**查看依赖。编辑父样式可传递继承的更改。用**更新段落样式**按当前格式重新定义样式。

4. 在**编辑文本样式**中设定**下一个样式**，按 **Return**（**Enter**）换段时自动切换。处理已有段落时选中这些段落，从首个样式的菜单选**应用 ... 然后下一个样式**。
