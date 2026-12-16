---
name: gimp-bezier-paths
title: "贝塞尔路径的锚点、控制柄与分段"
description: "精调曲率并连接多个分段，保留可编辑轮廓。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["路径", "贝塞尔", "锚点", "控制柄", "分段"]
sources:
  - title: "GIMP 3.0 — Paths"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-path.html"
  - title: "GIMP 3.0 — Path Properties"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-using-paths-properties.html"
---

# 贝塞尔路径的锚点、控制柄与分段

锚点固定路径位置，控制柄方向决定切线，长度决定影响范围。

`工具 > 路径`，快捷键 **B**

1. 在设计模式中单击建角点，按下并拖动建平滑点。在曲线转向处放锚点。
2. 拖动线段使它弯曲。单独拖一侧控制柄可做尖角，按住 **Shift** 恢复对称。
3. 按 **Cmd**（Windows/Linux 为 **Ctrl**）点线段插入节点，加按 **Shift** 点节点可删除。

![角点 · 切线控制柄 · 锚点](./assets/diagram.svg)

4. 激活末端后切到编辑模式，点首端闭合。设计模式下按 **Shift** 点空白处另起一段。
5. 用移动模式平移分段。在`窗口 > 可停靠对话框 > 路径`中改名，方便在 XCF 里区分。
