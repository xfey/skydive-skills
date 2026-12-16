---
name: miro-line-routing
title: "折线布线、曲线、标签与跨线桥"
description: "调整拐点，用跨线桥区分交叉线，再将线条样式批量应用到选区。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["折线布线", "直角折线", "曲线", "跨线桥"]
sources:
  - title: "Connection lines"
    url: "https://help.miro.com/hc/en-us/articles/360017730733-Connection-lines"
  - title: "Shortcuts and hotkeys"
    url: "https://help.miro.com/hc/en-us/articles/360017731033-Shortcuts-and-hotkeys"
---

# 折线布线、曲线、标签与跨线桥

调整拐点，用跨线桥区分交叉线，再将线条样式批量应用到选区。

1. 按 `L` 画线。按住 `Shift` 限制为水平、垂直或斜向直线，按住 `⌘`（`Ctrl`）避免吸附到附近对象。

2. 在线条的 `Type` 菜单选直线、直角折线或曲线。拖动蓝白控制点改变路径，双击白点消除多余拐折。

3. 选 `Type → Line jumps`，直线和折线交叉时自动显示跨线桥。曲线不支持跨线桥。改变粗细时箭头大小也会变化。

![直角折线 · 曲线 · 跨线桥](./assets/diagram.svg)

4. 双击连线或选 `+T` 添加标签。沿线拖动各标签，文字可保持水平或随线转向。单选标签可只删文字。

5. 在源线条选 `… → Copy style`。框选目标区域 → `Filter` 筛出连线 → `… → Paste style`，只更新线条样式。
