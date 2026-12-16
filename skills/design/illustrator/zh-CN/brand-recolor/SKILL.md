---
name: illustrator-brand-recolor
title: "重新着色图稿：协调颜色联动与全局色色板"
description: "重新着色图稿通过色轮重新映射选区颜色，全局印刷色色板可让多个对象同步改色。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [重新着色图稿, 全局色, 协调颜色, 颜色主题拾取器]
sources:
  - title: "重新着色图稿"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/modify-colors/recolor-artwork.html"
  - title: "重新着色选项概述"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/modify-colors/recolor-options-overview.html"
  - title: "创建印刷色色板"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-colors/use-swatches/create-process-color-swatches.html"
  - title: "选择具有相同填充和描边的对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/learn-painting-basics/select-objects-with-same-fill-and-stroke.html"
---

# 重新着色图稿：协调颜色联动与全局色色板

色轮作用于当前选区。修改全局色色板会更新文档中所有绑定到它的填充和描边。

1. **打开色轮**　按 **V** 选取图稿，执行 `编辑 > 编辑颜色 > 重新着色图稿`。沿圆周拖手柄改变色相。在色相与饱和度视图中，向内拖可降低饱和度。
2. **链接协调颜色**　启用链条图标可在旋转时保留色相夹角。取消链接可单独移动一种颜色。用**颜色主题拾取器**单击或拖选参考图稿可提取配色。

![保持三种颜色的色相夹角 · 原始配色 · 联动旋转三个色标](./assets/setup.svg)

3. **新建色板**　单击对话框外部应用配色。选中改色后的对象并激活填充，在 `窗口 > 色板` 点**新建色板**。将**颜色类型**设为**印刷色**并勾选**全局色**。
4. **绑定色板**　执行 `选择 > 相同 > 填充颜色` 并单击色板。对于描边，改选**描边颜色**并激活描边后再应用。颜色数值相同不会自动建立关联。
5. **同步更新**　双击全局色色板并启用**预览**。改变基色时，使用该色板淡色的对象保留各自的百分比。

![一个全局色控制多个对象 · 将全局色分配给各对象 · 编辑一次，同步更新填色](./assets/result.svg)
