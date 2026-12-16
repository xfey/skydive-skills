---
name: affinity-designer-spot-overprint
title: "斑点颜色、挖空与叠印"
description: "区分独立专色版和是否保留下方油墨的叠印设置。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["斑点", "挖空", "叠印", "执行斑点颜色"]
sources:
  - title: "Affinity Designer 2 · 斑点颜色"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Clr/spotClr.html"
  - title: "Affinity Designer 2 · 叠印"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Clr/overprint.html"
  - title: "Affinity Designer 2 · 导出设置"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ExportPersona/exportSettings.html"
---

# 斑点颜色、挖空与叠印

区分独立专色版和是否保留下方油墨的叠印设置。

1. 在**窗口 > 样本条**选择文档调色板。从面板菜单选择**添加全局颜色**，命名油墨，勾选**斑点**并单击**添加**。右下角圆点标识专色样本。

2. 将该样本应用到目标填充或笔画。导出 PDF 时启用**执行斑点颜色**保留独立专色版，关闭则将专色转换到输出色彩空间。

![斑点颜色、挖空与叠印 · 斑点 · 挖空 · 叠印](./assets/controls.svg)

3. 右键单击全局样本并选**叠印**，右上角弧形标签标识叠印。挖空会移除形状范围内的底色油墨，叠印保留底墨，交叠区域可能变深。

4. 叠印使用 CMYK **PDF/X** 流程。导出时**叠印黑色**单独控制 CMYK 黑色。交付制版前用叠印模拟查看分色结果。
