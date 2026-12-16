---
name: premiere-pro-transcript-rough-cut
title: "基于文本的编辑：源选区、序列剪辑与停顿筛选"
description: "选取源文稿插入对应素材，通过关联的序列转录稿进行波纹剪辑。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["基于文本的编辑", "转录稿", "停顿", "插入"]
sources:
  - title: "在 Premiere 中转录单个源文件 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/edit-video-using-text-based-editing/transcribe-individual-source-files.html"
  - title: "在 Premiere 中使用基于文本的编辑添加片段 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/edit-video-using-text-based-editing/add-clips-to-the-timeline-using-text-based-editing.html"
  - title: "在 Premiere 中使用基于文本的编辑功能编辑序列 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/edit-video-using-text-based-editing/edit-sequences-using-text-based-editing.html"
  - title: "在 Premiere 中检测并删除转录文稿中的停顿 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/edit-video-using-text-based-editing/detect-and-delete-pauses-in-transcripts.html"
---

# 基于文本的编辑：源选区、序列剪辑与停顿筛选

源转录稿选区标记素材范围，编辑动态序列转录稿可移动或删除对应声画。

1. 选**窗口 > 工作区 > 基于文本的编辑**，双击项目项。在**文本**中点**转录**，选**语言**并按需启用**发言者标签**。

2. 设好序列插入点，在源**转录稿**搜索并选择词句，点**插入**将对应素材写入已修补的轨道。

![选中文句插入对应素材](./assets/assembly.svg)

3. 点时间轴切到序列转录稿，选中文字按 **Cmd+X**（Windows **Ctrl+X**）剪切，在其他词句边界按 **Cmd+V**（Windows **Ctrl+V**）粘贴。

4. 打开筛选菜单选**停顿**，选中间隙，用**删除**波纹移除。受影响轨道上的相邻片段向前合拢。

5. 若少了半个字，按 **N** 在时间轴滚动修剪切点。错字可双击改文稿。静态转录稿无法驱动这些素材剪辑。

![波纹删除序列中的停顿](./assets/remove-pause.svg)
