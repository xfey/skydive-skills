---
name: sketchup-tags
title: "无标记几何体、标记文件夹与虚线"
description: "分离显隐管理与几何编辑，用按标记着色检查归属。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["标记", "无标记", "标记文件夹", "按标记着色", "虚线"]
sources:
  - title: "SketchUp · Controlling Visibility with Tags"
    url: "https://help.sketchup.com/zh-cn/sketchup/controlling-visibility-tags"
  - title: "SketchUp · Applying Dashed Lines to Tags"
    url: "https://help.sketchup.com/zh-cn/sketchup/applying-dashed-lines-layers"
  - title: "SketchUp · 创建场景"
    url: "https://help.sketchup.com/zh-cn/sketchup/creating-scenes"
---

# 无标记几何体、标记文件夹与虚线

**窗口 → 标记**（Windows **窗口 → 默认面板 → 标记**）管理可见性。旧版称为图层。让活动铅笔始终停在**无标记**（Untagged）。

- 所有原始边和面都画在无标记上。只给关闭的群组和组件分配组织用标记。不同标记下的散几何仍会相交粘连。

- 点**添加标记**并命名。选中容器后设置**实体信息 → 标记**。批量分配时选定标记，用**标记**工具单击各关闭的对象。

![标记群组  ·  内部边线无标记 · 按标记着色](./assets/controls.svg)

- 用**添加标记文件夹**建目录并拖入标记。文件夹的眼睛开关控制所有子项。标记已打开却看不见时，先打开上级文件夹。

- **按标记着色**用标记色块临时替代表面颜色。关闭后恢复材质显示。使用对比明显的色块可找出标记分配错误的对象。

- 在**虚线**列选择线型，并启用**样式 → 编辑 → 边线设置 → 虚线**。在场景中保存**可见标记**可切换不同显示组合。
