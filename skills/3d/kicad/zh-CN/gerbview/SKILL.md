---
name: kicad-gerbview
title: "Gerber 查看器图层对位与光圈检查"
description: "叠加光绘与钻孔数据，辨别光圈或极性问题。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["Gerber 查看器", "Gerber 查看器", "D 码", "Excellon", "比较模式"]
sources:
  - title: "KiCad 9.0 · Gerber 查看器 · 顶部工具栏"
    url: "https://docs.kicad.org/9.0/zh/gerbview/gerbview.html#顶部工具栏"
  - title: "KiCad 9.0 · Gerber 查看器 · 层管理器"
    url: "https://docs.kicad.org/9.0/zh/gerbview/gerbview.html#层管理器"
  - title: "KiCad 9.0 · Gerber 查看器 · 工具菜单"
    url: "https://docs.kicad.org/9.0/zh/gerbview/gerbview.html#工具菜单"
---

# Gerber 查看器图层对位与光圈检查

从工程管理器启动 **Gerber 查看器**。用各自的工具栏按钮载入 Gerber 光绘与 Excellon 钻孔文件，或打开制造 ZIP。

- **层管理器**用箭头标明活动层。切换可见性并双击色块，以区分钻孔、焊盘和外框。

- **比较模式**突出重叠层间差异。选取相距较远的孔，检查固定偏移、比例错误或镜像。

![叠加图层、孔位对齐、钻孔偏移](./assets/controls.svg)

- **D 码**标识光圈。在**工具**菜单列出 D 码查看定义。淡显负片对象可观察清除区域如何移除材料。

- 带属性的 **X2** 可按网络或器件高亮。Gerber 查看器导出 PCB 可能丢失负片几何，也无法恢复原始设计意图。
