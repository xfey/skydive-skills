---
name: powerpoint-svg-icons
title: "SVG 图标与可编辑形状转换"
description: "整体更改矢量图颜色，或转换路径后分别填色、编辑顶点。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [图标, SVG, 图形填充, 转换为形状]
sources:
  - title: "在 Microsoft 365 中编辑 SVG 图像 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/graphics-visuals/edit-svg-images-in-microsoft-365"
  - title: "在 Microsoft 365 中插入图标 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/powerpoint/insert-icons-in-microsoft-365"
---

# SVG 图标与可编辑形状转换

用`插入 > 图标`搜索图标库，或从`插入 > 图片`导入本地 SVG。锁定纵横比后拖动角部手柄可等比缩放。

1. 在**图形格式**中用**图形填充**整体换色，用**图形轮廓**修改描边。PNG 显示**图片格式**，没有可编辑的矢量路径。

2. 按 ⌘D（Windows 为 Ctrl+D）复制。在图形选项卡或右键菜单选**转换为形状**。若 Mac 版本没有该命令，可在 Windows 转换并保存，再用 Mac 打开。

![图形填充、转换为形状、取消组合](./assets/svg-icons.svg)

3. 在**选择窗格**展开组合，或用`形状格式 > 组合 > 取消组合`逐层拆到目标路径。一条复合路径仍可能包含多个分离区域。

4. 对成员应用**形状填充**或**编辑顶点**。剪切区域、渐变和文字在转换时可能变化，保留原 SVG 便于重新转换。
