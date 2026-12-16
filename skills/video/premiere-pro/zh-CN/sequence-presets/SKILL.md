---
name: premiere-pro-sequence-presets
title: "序列预设：时基、帧尺寸与音频布局"
description: "创建可复用序列预设，区分帧率、时间码显示格式与预览编码。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["序列设置", "时基", "像素长宽比", "轨道"]
sources:
  - title: "在 Premiere 中创建自定义序列预设"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-sequence/create-a-custom-sequence-preset.html"
  - title: "在 Premiere 中调整序列设置"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-sequence/sequence-settings-reference.html"
  - title: "在 Premiere 中调整序列设置"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-sequence/change-sequence-settings.html"
---

# 序列预设：时基、帧尺寸与音频布局

序列规定剪辑时间网格和画布，导入剪辑保留各自的源解释设置。

1. 按 **Cmd+N**（Windows **Ctrl+N**）执行**文件 > 新建 > 序列**。选择起始预设，在**设置 > 编辑模式**选**自定义**可使用更多时基选项。

2. **时基**决定每秒帧数，**显示格式**决定标尺标注。丢帧时间码在指定分钟边界跳过帧编号，保留实际画面帧。

3. 设置**帧大小**、**像素长宽比**与**场**。显示长宽比 = 宽 × 像素长宽比 ÷ 高。逐行素材通常选**无场（逐行扫描）**。

![相互独立的序列设置](./assets/controls.svg)

4. 在**轨道**中选择混合轨声道布局和初始音轨类型。创建序列前按输出路由确定立体声或多声道。

5. 在**视频预览**中选编码，点**保存预设**。已有序列用**序列 > 序列设置**调整。预览编码与导出格式各自独立。
