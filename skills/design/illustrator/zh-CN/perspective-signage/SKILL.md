---
name: illustrator-perspective-signage
title: "透视网格与透视选择：活动平面与投影控制"
description: "透视网格定义消失点，透视选择工具控制图稿在指定平面上的投影和移动，并可解除关联。"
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

# 透视网格与透视选择：活动平面与投影控制

活动平面决定边缘的汇聚方向。图稿越靠近消失点，显示尺寸越小。

1. **设置网格**　按 **Shift+P** 切到**透视网格工具**。在 `视图 > 透视网格 > 两点透视` 下选择预设。拖动视平线和消失点控件调整汇聚方向。
2. **切换平面**　用**透视选择工具**（**Shift+V**）操作平面切换控件，或按 **1** 选左平面、**2** 选水平面、**3** 选右平面、**4** 取消活动平面。

![选择活动平面 · 1 激活左平面 · 3 激活右平面](./assets/setup.svg)

3. **投影**　用 **Shift+V** 将平面图稿拖入活动平面。多个部件可先按 **Cmd+G**（Windows **Ctrl+G**）编组，保留相对位置。
4. **沿透视移动**　用 **Shift+V** 拖动可保持汇聚关系。按住 **Shift** 约束移动方向，或在拖动时按平面数字键转移图稿。
5. **隐藏与释放**　按 **Shift+Cmd+I**（Windows **Shift+Ctrl+I**）切换网格显示。`对象 > 透视 > 带透视释放` 保留投影外形，将对象转为普通图稿，之后移动不再跟随透视。

![两点透视 · 沿竖边对齐顶点 · 隐藏网格后仍保留透视外形](./assets/result.svg)
