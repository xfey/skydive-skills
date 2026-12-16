---
name: premiere-pro-preview-smart-render
title: "预览文件与智能渲染：区间、复用与编码匹配"
description: "按区间渲染回放预览，在导出时复用预览并判断哪些帧可直接复制。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["渲染预览", "智能渲染", "使用预览", "编解码器"]
sources:
  - title: "在 Premiere 中渲染序列片段"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/render-sequences-for-playback/render-a-section-of-a-sequence.html"
  - title: "在 Premiere 中渲染时使用预览文件"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/render-sequences-for-playback/use-preview-files-when-rendering.html"
  - title: "Premiere 中智能渲染支持的格式"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/render-sequences-for-playback/smart-rendering-supported-formats.html"
---

# 预览文件与智能渲染：区间、复用与编码匹配

预览缓存已处理帧。智能渲染将兼容的压缩帧直接复制到输出，省去再次编码。

1. 在**序列 > 序列设置 > 视频预览**选预览格式、编码与尺寸。较小尺寸有助回放，复用于导出时会限制细节。

2. 按 **I / O** 定范围。**序列 > 渲染入点到出点效果**（**Return**，Windows **Enter**）渲染红色段。**渲染入点到出点**还包括黄色段。

3. 绿色条表示已有预览。编辑会使受影响的预览失效。**序列 > 删除渲染文件**清理生成的预览并保留源剪辑。

![渲染条状态与区间命令](./assets/controls.svg)

4. 按 **Cmd+M**（Windows **Ctrl+M**），启用**媒体文件 > 常规 > 使用预览**复用有效渲染。输出编码不同时仍需编码。

5. 智能渲染要求兼容的编码与封装组合，且帧大小、帧率、比特率匹配，例如 QuickTime 中受支持的 ProRes。像素发生变化后需先渲染才能复用。
