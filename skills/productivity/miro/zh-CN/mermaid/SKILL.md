---
name: miro-mermaid
title: "Mermaid 双向编辑、布局与自由绘图副本"
description: "在源码和原生形状之间双向编辑，需要自由摆放时再转换副本。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["Mermaid 源码", "联动形状", "自由绘图副本"]
sources:
  - title: "Create Mermaid diagrams"
    url: "https://help.miro.com/hc/en-us/articles/7004628130962-Create-Mermaid-diagrams"
  - title: "Miro Diagrams"
    url: "https://help.miro.com/hc/en-us/articles/25275263961874-Miro-Diagrams"
---

# Mermaid 双向编辑、布局与自由绘图副本

在源码和原生形状之间双向编辑，需要自由摆放时再转换副本。

1. 打开 `Formats → Diagram → Build with code`，也可将 Mermaid 源码粘到空白画布，或拖入 `.mmd`、`.mermaid` 文件。

2. 在 `Focus mode` 打开代码面板。选源码可定位形状，选形状可高亮定义。修正语法错误后图表会重新渲染。

3. 直接编辑标签或点形状上的 `+` 扩展图形。将 `+` 拖到另一形状可连接已有节点，改动会回写源码。

![Mermaid 源码 · 联动形状 · 自由绘图副本](./assets/diagram.svg)

4. 在布局面板设置 `Direction`。`Fit to content` 让节点随文字变宽，`Multiple lines` 允许标签折行。编辑器的 `Wrap text` 只改变源码显示。

5. 选 `Switch to free-form → Create copy then switch` 保留联动原件。`Switch and replace` 会断开当前图表和 Mermaid 源码的联系。
