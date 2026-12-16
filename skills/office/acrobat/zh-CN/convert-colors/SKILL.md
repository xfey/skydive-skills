---
name: acrobat-convert-colors
title: "转换颜色、渲染方法与保留黑色"
description: "定向转换 RGB 对象到 CMYK，控制黑字、灰度及输出方法。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["转换颜色", "CMYK", "保留黑色", "渲染方法"]
sources:
  - title: "对文档进行色彩管理"
    url: "https://helpx.adobe.com/cn/acrobat/using/color-managing-documents.html"
  - title: "PDF 中的输出方法 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/output-intents-pdfs-acrobat-pro.html"
  - title: "使用“印前检查”工具更正问题区域 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/correcting-problem-areas-preflight-tool.html"
---

# 转换颜色、渲染方法与保留黑色

定向转换 RGB 对象到 CMYK，控制黑字、灰度及输出方法。

1. 打开`所有工具 > 使用印刷生产 > 转换颜色`。在**匹配条件**限定对象类型和颜色类型，例如 RGB 图像。文本或灰度另设规则，使已有印刷 CMYK 和专色不进入匹配范围。

2. 在**转换命令**选**转换为配置文件**，指定目标 CMYK 配置文件并设渲染方法。**相对比色**映射白点并裁剪超色域颜色，**可感知**可压缩照片的色域。绝对比色适合模拟纸色。

![RGB 图像 → 印刷 ICC → CMYK · 纯黑 → 仅 K 版 · 40% 黑的灰色 → 0 / 0 / 0 / 40](./assets/convert-colors.svg)

3. 勾选**保留黑色**保护纯黑文字及线稿。**将灰色提升为 CMYK 黑色**把匹配的灰度送入 K 通道。仅匹配 RGB 的规则会跳过灰度对象。

4. 指定页面，对副本应用转换，用**输出预览**分版核对。PDF/X 的输出方法描述预期印刷条件，单独指定该说明并不会改写对象的颜色数值。
