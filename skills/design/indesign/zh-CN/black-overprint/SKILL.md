---
name: indesign-black-overprint
title: "黑色、四色黑、套版色与叠印"
description: "为黑色对象选择印版，区分默认黑色叠印和手动叠印属性。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["黑色", "套版色", "四色黑", "叠印预览", "属性"]
sources:
  - title: "色板类型"
    url: "https://helpx.adobe.com/cn/indesign/desktop/apply-color/define-and-manage-color-assets/swatch-types.html"
  - title: "叠印描边和填色"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/color-output-and-separations/overprint-strokes-and-fills.html"
  - title: "更改黑色叠印设置"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/color-output-and-separations/change-the-black-overprint-setting.html"
  - title: "关于叠印"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/color-output-and-separations/about-overprinting.html"
---

# 黑色、四色黑、套版色与叠印

挖空会去掉重叠区域的底墨。叠印保留其他印版上的底墨。

1. **色板**　在 `窗口 > 颜色 > 色板` 中，[黑色] 为 K100。大面积实地可按印厂配方添加其他印刷色形成四色黑。[套版色] 在每块印版上都有墨，包括专色版，适合套准标记。

2. **自动**　在 `InDesign > 首选项 > 黑色外观`（Windows 为 `编辑 > 首选项`）中，**叠印 [黑色] 色板 (100%)** 只作用于满值的内置黑色。色调和另建的黑色色板不受此规则控制。

![挖空 · 隐藏黑版 · 青版留空 · 叠印 · 隐藏黑版 · 青版仍为实地](./assets/black-overprint.svg)

3. **手动**　在 `窗口 > 输出 > 属性` 分别设叠印填充和叠印描边。更改默认黑色首选项不会取消手动叠印。零油墨的白色对象若设为叠印可能消失。

4. **模拟**　按 `⌘⌥⇧Y`（`Ctrl+Alt+Shift+Y`）切换 `视图 > 叠印预览`。在分色预览隐藏黑版，底版出现空洞即表示挖空。
