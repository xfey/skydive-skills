---
name: premiere-pro-alpha-export
title: "Alpha 导出：ProRes 4444、透明度与独立遮罩"
description: "导出附带透明度的彩色视频，或单独渲染灰度 Alpha 遮罩。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Alpha 通道", "ProRes 4444", "QuickTime", "遮罩"]
sources:
  - title: "Premiere 中的基本视频导出设置"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/basic-video-settings.html"
  - title: "Premiere 中支持的导出文件格式"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/supported-export-file-formats.html"
  - title: "在 Adobe Premiere 中修改片段属性"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/modify-clip-properties/modifying-clip-properties-with-interpret-footage.html"
---

# Alpha 导出：ProRes 4444、透明度与独立遮罩

Alpha 记录覆盖程度。图形下方若有实心背景，透明区域在编码前就已被填满。

1. 关闭背景轨道输出，在**节目监视器**扳手菜单启用**透明度网格**。棋盘格显示未完全覆盖的区域。

2. 按 **Cmd+M**（Windows **Ctrl+M**）。在**媒体文件**选**格式 > QuickTime**，再选**视频 > 视频编解码器 > Apple ProRes 4444**。ProRes 422 系列不保留 Alpha。

3. 在**视频**中展开**更多**，**深度**选带 **+ Alpha** 的选项。关闭**仅渲染 Alpha 通道**，同时输出颜色与透明度。

![颜色与 Alpha 输出方式](./assets/controls.svg)

4. 另交遮罩时启用**仅渲染 Alpha 通道**。白色表示完全覆盖，黑色透明，灰色半透明。尺寸、帧率与导出区间须和彩色文件一致。

5. 按 **Cmd+I**（Windows **Ctrl+I**）回导，放在反差明显的背景上。若边缘有杂色，在项目项的**修改 > 解释素材**检查 Alpha 解释方式。
