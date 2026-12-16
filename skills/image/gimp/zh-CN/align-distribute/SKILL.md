---
name: gimp-align-distribute
title: "对齐锚点与等间距分布"
description: "相对参考对象对齐所选图层或路径，为大小不同的对象分配间隔。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["对齐和分布", "目标", "中心线", "等间隙", "几何变换"]
sources:
  - title: "GIMP 3.0 — Align and Distribute"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-align.html"
  - title: "GIMP 3.0 — Snap to Equidistance"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-view-snap-to-equidistance.html"
---

# 对齐锚点与等间距分布

目标锚点决定移动的是哪一点，参考对象决定它落在哪里。

`工具 > 变换工具 > 对齐和分布`，快捷键 **Q**

1. 在图层或路径中多选，再在工具选项中启用相应目标类型。3.0 在此使用对话框中的选择。
2. 采用内容范围可忽略透明留边，关闭则按完整图层矩形对齐。
3. 选择图像等参考对象。九点控件中选中心用于居中，选边缘点用于贴边。

![目标 · 中心线 · 等间隙](./assets/diagram.svg)

4. 点水平或竖直对齐按钮。双向居中时依次执行两个居中命令。
5. 三个以上目标要区分锚点等距与边缘空隙相等。交互移动时可开`视图 > 吸附到等距点`。
