---
name: illustrator-brand-recolor
title: "用重新着色图稿和全局色色板管理品牌色"
description: "联动旋转色相，从参考图提取配色，再把定稿颜色绑定到全局色色板。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [重新着色图稿, 全局色, 色彩和谐, 品牌色]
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

# 用重新着色图稿和全局色色板管理品牌色

把原标志留在旁边作参照。先试配色，定稿后再把各处用色关联到色板。

1. 选中标志副本，执行 `编辑 > 编辑颜色 > 重新着色图稿`。让色轮上的链条保持连接，沿圆周拖动一个色标，保留各色相间的夹角。
2. 断开链接后单独调强调色。向圆心拖可降低饱和度。若要从照片取色，用**颜色主题拾取器**在参考图上框一小块。

![保持三种颜色的色相夹角，原始配色，联动旋转三个色标](./assets/setup.svg)

3. 单击对话框外部确认配色。选中使用主色的形状，在 `窗口 > 色板` 点**新建色板**。
4. 将**颜色类型**设为**印刷色**，勾选**全局色**，命名为 **Brand**。用 `选择 > 相同 > 填充颜色` 选中同色对象，点新色板完成绑定。
5. 双击 **Brand**，开启**预览**再调色。若同色描边没跟着变，激活它的描边并套用同一色板。

![一个全局色控制多个对象，将全局色分配给各对象，编辑一次，同步更新填色](./assets/result.svg)
