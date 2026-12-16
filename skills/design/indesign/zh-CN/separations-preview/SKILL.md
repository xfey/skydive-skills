---
name: indesign-separations-preview
title: "分色预览与总墨量限制"
description: "单独查看印版，读取油墨百分比并定位超过印刷限值的区域。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["分色预览", "油墨限制", "总墨量", "叠印预览"]
sources:
  - title: "预览分色和油墨覆盖"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/color-output-and-separations/preview-color-separations-and-ink-coverage.html"
  - title: "叠印描边和填色"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/color-output-and-separations/overprint-strokes-and-fills.html"
  - title: "更改黑色叠印设置"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/color-output-and-separations/change-the-black-overprint-setting.html"
---

# 分色预览与总墨量限制

总墨量（TAC）为同一位置各色油墨百分比之和。一个 CMYK 像素最高可达 400%。

1. **印版**　打开 `窗口 > 输出 > 分色预览`，视图选分色。查看 CMYK 和具名专色行。点眼睛组合印版，按住 `⌘`（`Ctrl`）单击名称可隔离单版。

2. **读数**　移到图稿上读取各通道数值。单版默认显示为黑色。取消以黑色显示单个印版即可查看指定颜色。隐藏 K 版可判断细黑字下方是否挖空。

![CMYK 分色版 · 80 + 75 + 70 + 90 = 315% · 油墨限制 · 300% · 红色表示超出 15 个百分点](./assets/separations-preview.svg)

3. **阈值**　选择油墨限制，输入纸张和印机规定的限值。若限值为 300%，C80 + M75 + Y70 + K90 = 315%，超出 15 个百分点。灰度画面中超限区呈红色，越深表示超出越多。

4. **修正**　降低色板中的印刷色分量或调整原图分色。开启叠印预览再查看交叠处。预览只覆盖可见图层，不能呈现实际陷印或网点。
