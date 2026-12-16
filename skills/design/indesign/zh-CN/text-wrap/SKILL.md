---
name: indesign-text-wrap
title: "文本环绕轮廓、偏移量与例外"
description: "指定矩形或主体轮廓作为绕排范围，让个别文本框架忽略环绕。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["文本环绕", "检测边缘", "选择主体", "忽略文本环绕"]
sources:
  - title: "应用文本环绕"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/composition-and-text-wrapping/apply-text-wrap.html"
  - title: "设置文本排版"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/composition-and-text-wrapping/set-text-composition.html"
  - title: "将剪切路径应用于图像"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-lines-and-shapes/combine-and-convert-paths/apply-clipping-paths.html"
---

# 文本环绕轮廓、偏移量与例外

环绕对象划出文字避让区。文本框架可单独决定是否遵循该区域。

1. **形状**　选中对象，打开 `窗口 > 文本环绕`。**环绕定界框**按矩形避让，**环绕对象形状**沿轮廓避让。跳过对象会阻止文字排在对象两侧。

2. **轮廓**　选显示选项。在轮廓选项中，背景反差明显时用**检测边缘**，支持自动识别时可用**选择主体**。还可读取 Alpha 通道或 Photoshop 路径中的轮廓。

![定界框 · 沿矩形留出间距 · 对象形状 · 偏移轮廓随形状变化](./assets/text-wrap.svg)

3. **偏移**　正值增大留白，负值让文字向内靠近。矩形可解除链接分别设置四边。**环绕至**可限定单侧或最大区域。

4. **例外**　选择承接文字的框架，勾选 `对象 > 文本框架选项 > 忽略文本环绕`。若要求按堆叠顺序绕排，在排版首选项中启用文本环绕只影响下方文本。
