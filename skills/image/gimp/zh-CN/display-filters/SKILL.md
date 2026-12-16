---
name: gimp-display-filters
title: "显示滤镜的剪切警告与色觉模拟"
description: "标出浮点越界值，比较不同色觉条件下的颜色。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["显示滤镜", "原视图", "超色域警告", "色觉模拟", "工作区"]
sources:
  - title: "GIMP 3.0 — Display Filters"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-display-filter-dialog.html"
  - title: "GIMP 3.0 — New View"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-view-new.html"
---

# 显示滤镜的剪切警告与色觉模拟

显示滤镜仅作用于一个视图，改变屏幕显示，导出图像保持原样。

`视图 > 显示滤镜`

1. 用`视图 > 新建视图`开对照窗口，激活需要模拟的窗口。
2. 在左侧选**超色域警告**，用右箭头激活。点右侧条目查看设置。
3. 浮点图像可用不同颜色标出低于 0 的阴影和高于 1 的高光。根据警告逐项检查调整。

![原视图 · 超色域警告 · 色觉模拟](./assets/diagram.svg)

4. 添加**色盲视觉**并选类型。色相线索减弱时，检查相邻色调是否仍能区分。
5. 用勾选框暂停某项模拟，或用左箭头移除。针对特定印刷机的警告应使用 ICC 软打样。
