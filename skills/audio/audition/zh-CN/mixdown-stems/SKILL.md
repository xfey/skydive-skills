---
name: audition-mixdown-stems
title: "多轨混音范围、分轨与输出声道"
description: "选择导出范围，分别渲染轨道或总线，将信号分配到输出声道。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["多轨混音", "分轨", "混缩选项", "Media Encoder"]
sources:
  - title: "在 Audition 中保存和导出音频文件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/saving-and-exporting/saving-exporting-files1.html"
  - title: "将视频应用程序与 Adobe Audition 结合使用 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/video-and-surround-sound/video-applications.html"
  - title: "在 Audition 中编辑多声道文件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/importing-recording-and-playing/multichannel-audio-workflow.html"
  - title: "使用可视键盘快捷键和自定义快捷键 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/workspace-and-setup/finding-customizing-shortcuts.html"
---

# 多轨混音范围、分轨与输出声道

范围决定时间跨度，混缩选项决定哪些信号生成文件，声道分配决定文件内部布局。

1. 选择`文件 > 导出 > 多轨混音`。**整个会话**用完整时间线，**时间选区**按高亮范围导出，**选定的剪辑**限定参与混音的剪辑。

2. 要快捷导出，在`编辑 > 键盘快捷键`查找**整个会话**，在当前预设中检查或分配 **⌘⇧E**（Ctrl+Shift+E）。

![时间选区 · 共同的时间范围 · 轨道或总线分轨 · 统一起止点 · 输出声道 · 映射到目标位置](./assets/diagram.svg)

3. 选择**混缩选项 > 更改**。选择混音输出或各轨道、总线生成单独文件。用包含混响尾音的共同范围对齐分轨。

4. 重组混音时选总线或其成员轨道。两者一起叠加会重复共有信号。混音轨的非线性处理也会让分轨相加与整混不同。

5. 分别设**格式设置**和**采样类型**。要指定轨道到声道的映射，选`文件 > 导出 > 使用 Adobe Media Encoder 导出`，点**更改**调整默认只导出混音轨的路由。
