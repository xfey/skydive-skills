---
name: pixelmator-pro-font-features
title: "OpenType 特性、字体变体与替换"
description: "检查字形变体、可变字体和多色字形，再在文稿中统一替换字体。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["OpenType", "可变字体", "SVG 字体", "连字"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中修改字体"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix53569f10f/mac"
  - title: "在 Mac 版 Pixelmator Pro 中格式化文本字符"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix2919203b3/mac"
  - title: "Format characters"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/use-the-type-tool/format-characters"
---

# OpenType 特性、字体变体与替换

1. 按 `T` 选择文本图层或文字片段，在“键入”中选字体。用“格式 > 字体 > 显示字体”打开 macOS 字体窗口。

2. 在字体窗口中选“更多 > 排印”。可用的 OpenType 特性取决于当前字款和字符。

3. 按字体支持情况切换连字、替代字形或旧式数字。连字可把两个字母排成一个字形。确定字形后再微调字距。

![独立字形 / 连字 / 字重变体](./assets/diagram.svg)

4. 使用可变字体时，查看字体菜单实际列出的字款，选取已有的字重或字宽变体。改动字宽后检查换行，尤其要留意边界文本框。

5. OpenType-SVG 字体将图形存在字形中。按字体选择并检查导出后的颜色表现。若退回单色，可单独置入 SVG 图形固定外观。

6. 用“格式 > 字体 > 替换字体”统一替换文稿字体。在右侧逐项选择后点按“替换字体”。日后补装缺失字体也不会自动撤销替换。
