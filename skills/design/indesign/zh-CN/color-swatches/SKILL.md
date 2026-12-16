---
name: indesign-color-swatches
title: "印刷色、专色、色调与混合油墨色板"
description: "定义颜色所用油墨，创建关联色调并计算混合油墨系列。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["色板", "印刷色", "专色", "混合油墨", "色调"]
sources:
  - title: "色板类型"
    url: "https://helpx.adobe.com/cn/indesign/desktop/apply-color/define-and-manage-color-assets/swatch-types.html"
  - title: "创建并定义新色板"
    url: "https://helpx.adobe.com/cn/indesign/desktop/apply-color/define-and-manage-color-assets/create-and-define-new-swatches.html"
  - title: "创建和编辑色调"
    url: "https://helpx.adobe.com/cn/indesign/desktop/apply-color/define-and-manage-color-assets/create-and-edit-tints.html"
  - title: "创建混合油墨色板和组"
    url: "https://helpx.adobe.com/cn/indesign/desktop/apply-color/define-and-manage-color-assets/create-mixed-ink-swatches-and-groups.html"
  - title: "管理分色油墨"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/ink-and-color-management/manage-inks-for-separation.html"
---

# 印刷色、专色、色调与混合油墨色板

颜色类型决定色板使用哪些印版。屏幕上相近的颜色可能对应不同分色。

1. **印刷色**　在 `窗口 > 颜色 > 色板` 面板选择新建颜色色板。选印刷色和 CMYK，各通道百分比决定四色油墨的用量。

2. **专色**　选择专色可创建具名分色版。跨文件沿用相同油墨名称。可在油墨管理器中为重复专色指定别名，或按输出要求转成印刷色。

![印刷色色调 · C80 M40 → C40 M20 · 混合油墨组 · 固定专色加三档黑墨](./assets/color-swatches.svg)

3. **色调**　选择基色色板，调整色调（0% 至 100%），单击新建色板。C80 M40 的 50% 色调为 C40 M20。编辑基色会更新相关色调。专色色调仍使用同一印版。

4. **混合油墨**　已有专色色板时选新建混合油墨组。将至少一种专色与其他油墨组合。初始 20%、重复 2 次、递增 10% 得到 20/30/40%。创建前可预览组合。
