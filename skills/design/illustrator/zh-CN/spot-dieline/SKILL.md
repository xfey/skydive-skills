---
name: illustrator-spot-dieline
title: "给模切线设专色并用分色预览查版"
description: "让闭合刀线独占一块专色版，按印厂要求设叠印，检查刀线下方的印刷色。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [模切线, 刀版, 专色, 叠印预览, 分色预览]
sources:
  - title: "创建专色色板"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/use-swatches/create-spot-color-swatches.html"
  - title: "设置和管理叠印"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/apply-transparency-and-blending/set-up-and-manage-overprinting.html"
  - title: "预览分色"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/learn-color-basics/preview-color-separations.html"
  - title: "Illustrator 默认键盘快捷键"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/get-started/preferences-and-settings/default-keyboard-shortcuts-for-illustrator.html"
---

# 给模切线设专色并用分色预览查版

以 CMYK 贴纸为例，刀线暂用 **CutContour、0.25 pt**。专色名称、线宽和叠印方式以加工方规范为准。

1. 把唯一的闭合刀线放在印刷图案上方的 **Cut** 图层，设为无填色。按要求把背景延伸到刀线外侧的出血区。
2. 在 `窗口 > 色板` 点**新建色板**，选**颜色类型 > 专色**，命名为 **CutContour**。用醒目的颜色如 100% 洋红作显示色。

![把刀线与印刷图分开，刀线位于印刷层上方，底图延伸至刀线外](./assets/setup.svg)

3. 激活**描边**，应用该专色并设 **0.25 pt**，保留单条中心路径。轮廓化描边会产生两条切割边。
4. 若要求刀线叠印，在 `窗口 > 属性` 勾选**叠印笔触**，按 **Option+Shift+Cmd+Y**（Windows **Alt+Shift+Ctrl+Y**）打开 `视图 > 叠印预览` 查看合成效果。
5. 在 `窗口 > 分色预览` 勾选**叠印预览**。按住 **Option**（Windows **Alt**）点专色版的眼睛，单独查看一圈刀线。恢复全部印版后隐藏刀版，检查底图有无白缝。

![逐版检查分色，专色版仅有一条闭合刀线，只看四色版，底图没有白缝](./assets/result.svg)
