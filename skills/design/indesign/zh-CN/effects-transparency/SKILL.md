---
name: indesign-effects-transparency
title: "效果目标、组混合与透明度混合空间"
description: "指定透明度作用的框架部件，控制组内对象与背景的混合方式。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["效果", "不透明度", "隔离混合", "透明度混合空间"]
sources:
  - title: "应用不透明度和透明度效果"
    url: "https://helpx.adobe.com/cn/indesign/desktop/apply-color/advanced-color-techniques/apply-opacity-and-transparency-effects.html"
  - title: "用隔离和挖空控制混合"
    url: "https://helpx.adobe.com/cn/indesign/desktop/apply-color/advanced-color-techniques/control-blending-with-isolation-and-knockouts.html"
  - title: "透明度效果选项和设置"
    url: "https://helpx.adobe.com/cn/indesign/desktop/apply-color/advanced-color-techniques/transparency-effects-options-and-settings.html"
---

# 效果目标、组混合与透明度混合空间

效果面板中的高亮行决定不透明度、混合模式或效果作用于哪个部分。

1. **范围**　选中框架，打开 `窗口 > 效果`。对象作用于整个框架。描边、填充和文本分别控制单个部件。填充设为 40% 时文字和描边仍可完全不透明。

2. **效果**　先选目标行，再从 **fx** 选择阴影或羽化。双击 fx 图标可编辑。拖动图标到另一个目标可移动效果，按住 `⌥`（`Alt`）拖动可复制。

![对象 · 40% · 文字、描边、填充一起变淡 · 填充 · 40% · 文字和描边保持不透明](./assets/effects-transparency.svg)

3. **编组**　编组并显示面板选项。隔离混合将成员的混合模式限制在组内。挖空组阻止下方成员在组内重叠处透出。

4. **空间**　在 `编辑 > 透明度混合空间` 选文档 CMYK 用于四色印刷，或选文档 RGB 用于 RGB 输出。此设置影响含透明对象的跨页混合计算。PDF 颜色转换另行设置。
