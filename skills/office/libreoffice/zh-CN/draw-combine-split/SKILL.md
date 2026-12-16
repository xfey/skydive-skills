---
name: libreoffice-draw-combine-split
title: "组合、联合与分离"
description: "在可编辑组合与带孔的复合形状之间选择。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "组合", "联合", "分离"]
sources:
  - title: "结合对象与构造形状"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/guide/combine_etc.html"
  - title: "组合对象"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/guide/groups.html"
  - title: "拆分"
    url: "https://help.libreoffice.org/latest/zh-CN/text/simpress/01/13150000.html"
  - title: "绘图快捷键"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/04/01020000.html"
---

# 组合、联合与分离

选中两个或多个二维对象。Draw 中**组合**与**联合**保留的信息不同。

1. 用`形状 > 组合形状 > 组合`（`⌘⇧G`，Windows/Linux 为 `Ctrl+Shift+G`）整体移动或缩放，保留各对象独立的填充、线条与身份。

2. 按 `F3` 编辑组合成员，按 `⌘F3`（`Ctrl+F3`）退出组合编辑。取消组合可还原独立对象。

![组合 · 联合 · 分离](./assets/draw-combine-split.svg)

3. `形状 > 联合`（`⌘⇧K`，Windows/Linux 为 `Ctrl+Shift+K`）使用底层对象属性生成单一复合形状。两个填充轮廓重叠处形成孔洞。

4. `形状 > 分离`可拆开组成路径。原有的独立样式已丢失，因此分离与取消组合的结果不同。
