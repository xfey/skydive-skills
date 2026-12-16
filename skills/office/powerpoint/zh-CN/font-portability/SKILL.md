---
name: powerpoint-font-portability
title: "替换字体与嵌入可编辑字体"
description: "整份替换字体，选择保存时嵌入已用字符或完整字体。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [替换字体, 嵌入字体, 保存, 主题字体]
sources:
  - title: "更改演示文稿中的字体 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/change-the-fonts-in-a-presentation"
  - title: "Replace Fonts in PowerPoint 365 for Mac | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/textandfonts/365-mac/replace-fonts.html"
  - title: "Embed Fonts in PowerPoint 2016 for Mac | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/textandfonts/2016-mac/embed-fonts.html"
---

# 替换字体与嵌入可编辑字体

Mac 从菜单栏打开`格式 > 替换字体`（Windows 用`开始 > 替换 > 替换字体`）。在**替换**选原字体，在**替换为**选新字体。

1. 选择覆盖所需文字的字体。仅含西文字形的字体无法显示中文。新占位符还应在`设计 > 变体 > 字体`中设置主题字体对。

2. 打开`PowerPoint > 设置 > 保存`（旧版 Mac 为**偏好设置**，Windows 为`文件 > 选项 > 保存`）。为当前文稿勾选**将字体嵌入文件**。

![替换字体 (A → B)，已用字符 (文件较小)，所有字符 (便于编辑)](./assets/font-portability.svg)

3. **仅嵌入演示文稿中使用的字符**可减小文件，中文字体尤其明显。新增字符可能回退。字体许可允许编辑时，选**嵌入所有字符**更便于后续改字。

4. 保存为 PPTX。若提示字体限制嵌入，可替换该字体或导出固定版式 PDF。同一字号下换字体也可能改变换行。
