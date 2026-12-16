---
name: premiere-pro-transcript-rough-cut
title: "从源转录稿挑采访金句并精简停顿"
description: "从源转录稿插入原声，在序列转录稿重排段落并波纹删除多余停顿。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["基于文本的编辑", "转录稿", "停顿", "采访"]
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

# 从源转录稿挑采访金句并精简停顿

从源转录稿找素材，切到序列转录稿再改成片顺序。

1. 选**窗口 > 工作区 > 基于文本的编辑**。在**项目**双击采访素材，在**文本**面板点**转录**，选**语言**，双人采访开启**发言者标签**。
2. 把时间轴播放头放到组接点。回到源素材，在**转录稿**搜索关键词，选中完整句子，点**插入**。继续挑选其他回答。

![选中文句插入对应素材](./assets/assembly.svg)

3. 点时间轴，让转录稿切到序列。选中一句，按 **Cmd+X**（Windows **Ctrl+X**）剪切，在另一段回答前按 **Cmd+V**（Windows **Ctrl+V**）粘贴。
4. 点筛选图标选**停顿**。逐个试听长停顿，用**删除**波纹移除单处，强调句之前保留换气。
5. 若少了半个字，按 **N** 在时间轴滚动修剪切点。错字可双击改文稿。静态转录稿无法驱动这些素材剪辑。

![波纹删除序列中的停顿](./assets/remove-pause.svg)
