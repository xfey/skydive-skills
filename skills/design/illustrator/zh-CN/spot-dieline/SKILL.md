---
name: illustrator-spot-dieline
title: "专色分色：模切轮廓、叠印笔触与分色预览"
description: "专色色板定义独立刀版，叠印笔触决定下方印刷色是否被挖空。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [模切线, 专色, 叠印笔触, 叠印预览, 分色预览]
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

# 专色分色：模切轮廓、叠印笔触与分色预览

图层便于管理刀线。实际生成独立色版的是应用在描边上的专色色板。

1. **准备轮廓**　在 `窗口 > 图层` 中将一条无填充的闭合路径放在印刷图稿上方。按要求将满版图稿延伸到刀线外的出血区。
2. **定义油墨**　在 `窗口 > 色板` 选**新建色板 > 颜色类型 > 专色**。严格按输出方指定的名称命名。同显示色的印刷色色板不会生成独立版。

![把刀线与印刷图分开 · 刀线位于印刷层上方 · 底图延伸至刀线外](./assets/setup.svg)

3. **指定描边**　以 100% 色调将专色应用到描边。线宽按输出要求设置，例如 0.25 pt。轮廓化描边会把单条中心线变成两条边。
4. **控制挖空**　按需在 `窗口 > 属性` 勾选**叠印笔触**。按 **Option+Shift+Cmd+Y**（Windows **Alt+Shift+Ctrl+Y**）切换 `视图 > 叠印预览`，模拟下方油墨。
5. **检查色版**　在 CMYK 文档的 `窗口 > 分色预览` 勾选**叠印预览**。按住 **Option**（Windows **Alt**）点专色版眼睛可单独查看。恢复全部后隐藏专色，检查印刷色有无白缝。眼睛图标只影响预览。

![逐版检查分色 · 专色版仅有一条闭合刀线 · 只看四色版，底图没有白缝](./assets/result.svg)
