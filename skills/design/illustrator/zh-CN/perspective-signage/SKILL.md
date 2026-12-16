---
name: illustrator-perspective-signage
title: "在双点透视的两面墙上放置招牌"
description: "把平面招牌分别贴合左右透视平面，移动时保持边缘指向消失点。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [透视网格, 透视选择工具, 双点透视, 消失点]
sources:
  - title: "在透视中绘制对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/draw-objects-in-perspective.html"
  - title: "在透视网格上绘制和修改对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/draw-and-modify-objects-on-perspective-grid.html"
  - title: "Illustrator 默认键盘快捷键"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/get-started/preferences-and-settings/default-keyboard-shortcuts-for-illustrator.html"
---

# 在双点透视的两面墙上放置招牌

街角两侧的招牌共用一条视平线，上沿分别指向不同的消失点。

1. 按 **Cmd+G**（Windows **Ctrl+G**）把平面招牌编组并保留第二份。按 **Shift+P** 选**透视网格工具**，使用两点透视网格。
2. 按 **Shift+V** 选**透视选择工具**，按主键盘数字 **1** 激活左平面。把第一块平面招牌拖到网格上。

![选择招牌所在的墙面，1 激活左平面，3 激活右平面](./assets/setup.svg)

3. 按 **3** 激活右平面，拖入第二份招牌。沿中央竖边对齐两块招牌靠近街角的端点。
4. 用 **Shift+V** 将招牌拖向消失点，远处尺寸会随之缩小。地面图形用 **2**，按 **4** 取消活动平面。
5. 按 **Shift+Cmd+I**（Windows **Shift+Ctrl+I**）隐藏网格。若要保留投影外形并自由编辑，选 `对象 > 透视 > 带透视释放`。

![两块招牌共用一条视平线，沿竖边对齐近端，隐藏网格后边缘仍然汇聚](./assets/result.svg)
