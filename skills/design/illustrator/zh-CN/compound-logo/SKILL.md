---
name: illustrator-compound-logo
title: "形状生成器与路径查找器：区域编辑和复合形状"
description: "形状生成器可合并或擦除指定区域，路径查找器的形状模式可保留原路径以便调整。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [形状生成器, 路径查找器, 复合形状, 减去顶层]
sources:
  - title: "使用形状生成器工具创建形状"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/create-shapes-using-the-shape-builder-tool.html"
  - title: "使用路径查找器创建复合形状"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/create-compound-shapes-with-pathfinder.html"
  - title: "路径查找器面板概述"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/pathfinder-panel-overview.html"
---

# 形状生成器与路径查找器：区域编辑和复合形状

直接改写轮廓时可逐区编辑。需要交叠结果随组成路径变化时，使用复合形状。

1. **合并**　选中相交路径，按 **Shift+M** 切到**形状生成器工具**。悬停预览区域，拖过内部边缘即可去掉接缝并合并相邻区域。
2. **擦除**　按住 **Option**（Windows **Alt**）单击或拖过要移除的区域。以上操作会直接修改路径。

![形状生成器合并区域 · 两条相交路径 · 拖过两条内部边缘](./assets/setup.svg)

3. **选择模式**　按 **Shift+Cmd+F9**（Windows **Shift+Ctrl+F9**）打开 `窗口 > 路径查找器`。**合并**连接外轮廓。对于两个形状，**交集**只保留交叠区，**差集**移除交叠区。
4. **保留可调的镂空**　将裁切路径放在底形上方。选中两者，按住 **Option**（Windows **Alt**）点**形状模式**中的**减去顶层**。直接单击会固定相减结果。
5. **编辑组件**　用**直接选择工具**（**A**）或**图层**面板移动组件。路径查找器中的**释放复合形状**可恢复各原始对象，**扩展**只保留运算后的轮廓。

![路径查找器的实时减去顶层 · 减去顶层路径 · 移动同一复合形状内的组件](./assets/result.svg)
