---
name: affinity-photo-panorama-stitch
title: "全景对齐、接缝蒙版与边缘填充"
description: "调整源图像网格和重叠区贡献，再裁切或重建透明边缘。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["修复缺失区域", "全景", "拼接全景", "源图像蒙版", "裁切不透明"]
sources:
  - title: "Affinity Photo 2 · 拼接全景"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Panorama/panorama_stitching.html"
  - title: "Affinity Photo 2 · 编辑全景"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Panorama/panorama_editing.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 全景对齐、接缝蒙版与边缘填充

调整源图像网格和重叠区贡献，再裁切或重建透明边缘。

1. 选择 **文件 > 新建全景 > 添加**，载入重叠图像后单击 **拼接全景**。在 **全景** 中选所需预览，单击 **确定** 进入编辑。

2. 按 **A** 使用 **变换源图像工具**。拖动中央手柄重新定位图像。调整角点手柄，使源图像网格与重叠区内对应特征对齐。

![全景对齐、接缝蒙版与边缘填充 · 拼接全景 · 源图像蒙版 · 裁切不透明](./assets/controls.svg)

3. 先选定源图像。用 **添加到源图像蒙版**（**L**）涂入该帧内容，用 **从源图像蒙版中擦除**（**U**）撤去贡献，使另一帧显露。

4. 按 **C** 选择 **裁切不透明** 排除透明区。要保留较宽画幅，在 **应用** 前启用 **修复缺失区域**，渲染时会重建缺失边缘。
