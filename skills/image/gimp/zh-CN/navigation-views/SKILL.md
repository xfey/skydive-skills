---
name: gimp-navigation-views
title: "独立视图与导览定位"
description: "保留全图视图，同时放大另一视图处理像素细节。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["新建视图", "缩放", "导览", "点对点", "工作区"]
sources:
  - title: "GIMP 3.0 — New View"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-view-new.html"
  - title: "GIMP 3.0 — Navigation Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-navigation-dialog.html"
---

# 独立视图与导览定位

两个视图共享图像、撤消历史和图层，放大比例可以各自设置。

`视图 > 新建视图`

1. 让一个窗口容纳整张画布，另一个窗口设为 **100%** 或更大。
2. 启用`视图 > 点对点`以像素为依据显示，否则打印分辨率也会影响显示尺寸。
3. 打开`窗口 > 可停靠对话框 > 导览`，拖预览矩形平移当前视图。

![完整画布 · 放大细节 · 可见范围](./assets/diagram.svg)

4. 在状态栏缩放框输入精确百分比。按住鼠标中键拖动画面可临时平移。
5. 需要独立编辑时用`图像 > 再制`。在共享视图中修改会立刻反映到另一个窗口。
