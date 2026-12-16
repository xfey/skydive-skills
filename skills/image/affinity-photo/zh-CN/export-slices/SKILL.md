---
name: affinity-photo-export-slices
title: "导出角色的切片、比例与路径组成"
description: "按多种比例导出图层或可见区域，并将变更的切片同步到文件夹。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["导出角色", "创建切片", "连续", "图层", "切片", "比例后缀"]
sources:
  - title: "Affinity Photo 2 · 使用导出角色导出"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/ExportPersona/exportPersona.html"
  - title: "Affinity Photo 2 · 切片面板（仅导出角色）"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/ExportPersona/slicesPanel.html"
  - title: "Affinity Photo 2 · 图层面板（仅导出角色）"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/ExportPersona/exportPersona_layersPanel.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 导出角色的切片、比例与路径组成

按多种比例导出图层或可见区域，并将变更的切片同步到文件夹。

1. 在 **导出角色 > 图层** 选中图层或分组，单击 **创建切片** 仅导出该项。按 **S** 使用 **切片工具** 绘制区域，可包含区域内所有可见图层。

2. 展开 **切片** 条目。添加格式，并在每个格式下添加 **1x**、**2x**、**3x** 尺寸行。DPI 影响基准尺寸。144 DPI 文档的 64 px 切片分别导出 32、64、96 px。

![导出角色的切片、比例与路径组成 · 图层 · 切片 · 比例后缀](./assets/controls.svg)

3. 在路径栏组合 **切片名称** 与 **比例后缀**。2x 和 3x 加上 @2x 或 @3x，1x 不加后缀。斜杠创建子文件夹。复制导出设置可将整组配置复用于其他切片。

4. 勾选所需条目并单击 **导出切片 (n)**。选择文件夹后即可开启 **连续**，切片内容改变时会自动重新导出受影响的切片。
