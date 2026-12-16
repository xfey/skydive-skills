---
name: indesign-booklet-imposition
title: "打印小册子、双联骑马订与爬移"
description: "计算纸张数，识别拼版页对并在套叠纸张间分配爬移量。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["打印小册子", "双联骑马订", "拼版", "爬移"]
sources:
  - title: "为小册子打印进行文档拼版"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/print-booklets/impose-documents-for-booklet-printing.html"
  - title: "小册子类型"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/print-booklets/booklet-types.html"
  - title: "调整小册子中的页面移位设置"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/print-booklets/adjust-creep-settings-in-booklets.html"
  - title: "预览小册子打印"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/print-booklets/preview-booklet-printing.html"
---

# 打印小册子、双联骑马订与爬移

打印小册子在输出时生成印刷跨页，页面面板保留原阅读顺序。

1. **设置**　选 `文件 > 打印小册子 > 设置`，指定**双联骑马订**。设置范围，在打印设置中选纸张尺寸、方向和标记。纸张应容纳并排的两个页面及印刷附加区域。

2. **计数**　每张纸折后承载四页。总页数向上补到 4 的倍数再除以 4。10 页需补两页空白，共三张纸。

![外张 · 正反两面 · 左侧装订 · 内张 · 中心跨页为 4–5](./assets/booklet-imposition.svg)

3. **页对**　在预览中，左侧装订的八页册外张正面为 8 和 1，背面为 2 和 7。内张为 6 和 3、4 和 5。装订方向会影响左右位置。

4. **爬移**　负值固定封面，使内张内容朝书脊移动。正值固定中心跨页。多张纸时每张递变量为总爬移量 ÷（纸张数 − 1），由左右两页平分。
