---
name: powerpoint-guides-grid
title: "绘图参考线、网格间距与临时取消吸附"
description: "用参考线固定页边距，区分网格步长和对象之间的吸附提示。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [参考线, 网格线, 智能参考线, 对齐网格]
sources:
  - title: "使用键盘快捷方式创建 PowerPoint 演示文稿 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/powerpoint/use-keyboard-shortcuts-to-create-powerpoint-presentations"
  - title: "Adding More Guides in PowerPoint 2016 for Mac | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/interface/2016-mac/adding-more-guides.html"
  - title: "Gridlines in PowerPoint 365 for Windows | Indezine"
    url: "https://www.indezine.com/products/powerpoint/learn/interface/365/gridlines.html"
---

# 绘图参考线、网格间距与临时取消吸附

按 ⌘⌥⌃G（Windows 为 Alt+F9）切换参考线，Shift+F9 切换网格线。在**视图**中显示**标尺**。Mac 从`视图 > 参考线`设置静态或动态参考线（Windows 在`视图 > 显示`中选择**参考线**、**网格线**）。标尺零点在中心。

1. 拖动参考线读取偏移。按住 ⌘ 拖动可复制（Windows 按 Ctrl），也可右键单击画布添加水平或垂直参考线。

2. 宽度为 W、左右边距为 m 时，垂直参考线放在 ±(W/2 − m)。将线拖出幻灯片即可移除。

![边距 (±(W/2 − m))，网格步长 (Δx)，智能参考线 (等间距)](./assets/guides-grid.svg)

3. Windows 单击**显示**组右下角的启动器。在**网格和参考线 > 间距**设置步长。隐藏网格后**对象与网格对齐**仍可生效，拖动时按 Alt 临时取消吸附。

4. 对象中心、边缘对齐或间隔相等时会出现动态参考线或**智能参考线**。静态参考线位置固定，两者放映时均不可见。
