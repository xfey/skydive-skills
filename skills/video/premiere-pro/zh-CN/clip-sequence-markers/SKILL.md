---
name: premiere-pro-clip-sequence-markers
title: "标记：剪辑与序列范围、持续时间及提示点类型"
description: "设置点标记或范围标记，区分注释、章节、分段与旧版 Flash 提示点。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["剪辑标记", "序列标记", "章节标记", "Flash 提示点"]
sources:
  - title: "Premiere 中的标记概述"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/apply-labeling/overview-of-markers.html"
  - title: "在 Premiere 中为片段添加标记"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/apply-labeling/add-a-marker-to-a-clip.html"
  - title: "在 Premiere Pro 中查找、移动和删除标记"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/apply-labeling/find-move-and-delete-markers.html"
---

# 标记：剪辑与序列范围、持续时间及提示点类型

剪辑标记跟随源帧，序列标记位于序列标尺上。

1. 在**源监视器**打开源素材，按 **M** 执行**标记 > 添加标记**。包含该源帧的实例会显示此标记。

2. 添加序列标记时，点时间轴，取消选择剪辑后按 **M**。启用**标记 > 波纹序列标记**可让序列标记随波纹编辑移动。

3. 打开**窗口 > 标记**，双击标记。设置名称、颜色与**持续时间**。零表示单点，正值表示范围。

![标记归属与持续时间](./assets/controls.svg)

4. 备注选**注释标记**，支持导航的交付选**章节标记**，定时区段选**分段标记**，旧版 ActionScript 元数据选 **Flash 提示点**。能否导出取决于格式。

5. 按 **Shift+M** 跳到下一标记，**Shift+Cmd+M**（Windows **Ctrl+Shift+M**）跳到上一标记。标记面板对载入的源显示源时间码，对时间轴选区显示序列时间码。
