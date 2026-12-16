---
name: premiere-pro-color-mode-groups
title: "颜色模式：自定义组与共享操作"
description: "跨不连续剪辑共享颜色操作，复制调色时保留组关系。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "27.0"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["颜色模式", "自定义组", "片段网格", "调色管理"]
sources:
  - title: "Adobe Premiere 中的颜色模式"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-mode-fundamentals/color-mode-basics.html"
  - title: "在 Premiere 中使用自定义组进行颜色分级"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-mode-fundamentals/using-custom-groups.html"
  - title: "在 Premiere 中使用片段网格"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-mode-fundamentals/about-the-clip-grid.html"
---

# 颜色模式：自定义组与共享操作

在 Premiere 27.0 中，组承载共享操作。剪辑可同时属于多个组，并保留各自的调整。

1. 在**颜色**模式打开当前序列。在**片段网格**用**筛选条件**和**排序**按源媒体、日期或场景元数据整理剪辑。

2. 按住 **Cmd**（Windows **Ctrl**）单击分散的缩略图，或按 **Shift** 单击选择连续范围。在**颜色控件**中找到**选择**。

3. 点选区内的 **+** 添加**调整**或**样式**操作，选区会转为组。双击组名重命名。

![颜色组重叠关系](./assets/controls.svg)

4. 悬停组内操作，缩略图会显示成员徽标。组内修改作用于全部成员，单独修正时使用组外的剪辑操作。

5. 按 **Cmd+C**（Windows **Ctrl+C**）复制调色。右键目标选**将调色粘贴到此片段 > 粘贴以保留组关系**，继续共享组操作。
