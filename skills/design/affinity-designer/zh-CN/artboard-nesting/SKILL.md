---
name: affinity-designer-artboard-nesting
title: "画板边界与嵌套内容"
description: "按选取项创建画板、跨画板移动子对象，并保留嵌套框架。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["选取项", "插入画板", "更改父级", "画板工具"]
sources:
  - title: "Affinity Designer 2 · 添加和移除画板"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Artboards/artboards_addDelete.html"
  - title: "Affinity Designer 2 · 移动画板内容"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Artboards/artboards_objectControl.html"
  - title: "Affinity Designer 2 · 关于画板"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Artboards/artboards_about.html"
  - title: "Affinity Designer 2 · 放置内容"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Media/placeImages.html"
---

# 画板边界与嵌套内容

按选取项创建画板、跨画板移动子对象，并保留嵌套框架。

1. 在**文件 > 新建**中勾选**创建画板**生成首个画板。要匹配已有图稿，用**画板工具**将**大小**设为**选取项**，再单击**插入画板**。**文档**采用原页面大小。也可在粘贴板上拖出自定义矩形。

2. 用该工具按 **⌘**（**Ctrl**）单击，输入尺寸并设置锚点。要创建非矩形边界，选中单个形状，执行**图层 > 将对象转换为画板**。

![画板边界与嵌套内容 · 选取项 · 插入画板 · 更改父级](./assets/controls.svg)

3. 画板内绘制的对象嵌套在画板下，超出边缘的部分被裁切。启用**图层**面板的**编辑所有图层**，将图稿拖到另一画板即可更换父级。展开目标行查看层级。

4. 需要嵌套框架时，执行**图层 > 将画板转换为对象**，把所得容器拖到外层画板名称上。原有子对象仍在其中。要显示其他文件中的画板，用**文件 > 放置**，再从上下文工具栏选择**画板**。
