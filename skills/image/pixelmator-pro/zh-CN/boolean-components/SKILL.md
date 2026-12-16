---
name: pixelmator-pro-boolean-components
title: "布尔运算与可编辑形状组件"
description: "按重叠区域与图层顺序组合矢量，保留可修改的源形状。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["联合形状", "减去形状", "相交形状", "排除形状"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中合并形状"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixfd33bcf51/mac"
  - title: "Mac 版 Pixelmator Pro 中的键盘快捷键和手势"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix71a3304c4/mac"
---

# 布尔运算与可编辑形状组件

1. 选择至少两个形状图层，按住 ⌃ 点按“图层”中的所选行。减法运算以最上层为裁切形状。

2. “联合形状”可保留两者覆盖的全部区域。用形状工具绘制时，在拖出新形状前按住 ⇧ 可直接结合。

3. “减去形状”会挖掉下层被上层覆盖的区域。绘制时按住 ⌥ 可执行减法。交换顺序可保留另一侧。

![结合 / 减去顶层 / 相交与排除](./assets/diagram.svg)

4. “相交形状”只保留重叠区域（绘制时按住 ⇧⌥）。“排除形状”则挖去重叠区，保留两侧。

5. 多于两个形状时，先合并下方形状，再对最上层执行减去、相交或排除。展开箭头可编辑各组件，结果随之更新。

6. 组件调整完毕后，按住 ⌃ 点按合并形状图层，选“合并形状组件”。合并后不再分别保留原来的子图层。
