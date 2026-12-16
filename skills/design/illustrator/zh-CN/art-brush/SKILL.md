---
name: illustrator-art-brush
title: "艺术画笔：伸展参考线、方向与着色"
description: "艺术画笔的缩放选项决定原稿如何适应路径长度，以及哪些区域保留原有比例。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [艺术画笔, 伸展参考线, 淡色, 着色]
sources:
  - title: "创建画笔"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/create-brushes.html"
  - title: "画笔面板概述"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/brushes-panel-overview.html"
  - title: "修改画笔"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/modify-brushes.html"
---

# 艺术画笔：伸展参考线、方向与着色

艺术画笔沿描边铺放一次原稿。若改变路径长度时要保留两端的长度，可用参考线限定伸展区域。

1. **创建**　选中矢量原稿，按 **F5** 打开 `窗口 > 画笔`，点**新建画笔 > 艺术画笔**。**方向**箭头决定原稿哪一端对应路径起点。
2. **缩放**　**伸展以适合描边长度**让整幅原稿纵向伸展。**按比例缩放**会让粗细也随长度变化。

![在参考线之间伸展 · 黑色矢量原稿 · 仅伸展两条参考线之间的部分](./assets/setup.svg)

3. **保护两端**　选**在参考线之间伸展**。将两条虚线拖到两端细节的内缘，长度变化只分配到参考线之间。
4. **着色**　在**着色 > 方法**中选**淡色**，黑色映射为描边色，灰色映射为较浅的色调。选**无**保留原色。按 **B** 绘制，或选中路径后点画笔缩略图。
5. **修改范围**　双击画笔，修改后选**应用到描边**可更新已有描边。只改一条时用**所选对象的选项**。`对象 > 扩展外观` 会断开画笔关联。

![描边长度与淡色 · 较短路径 · 加长路径，两端尺寸不变](./assets/result.svg)
