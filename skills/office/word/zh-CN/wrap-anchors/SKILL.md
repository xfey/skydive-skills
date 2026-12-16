---
name: word-wrap-anchors
title: "图片文字环绕、编辑顶点与对象锚点"
description: "沿浮动图片轮廓调整文字流向，区分页面位置和段落锚点。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["环绕文字", "编辑环绕顶点", "锁定标记", "对象随文字移动"]
sources:
  - title: "在 Word 中使文字环绕图片 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/training/wrap-text-around-a-picture-in-word"
  - title: "在 Word 中换行文本和移动图片 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/wrap-text-and-move-pictures-in-word"
---

# 图片文字环绕、编辑顶点与对象锚点

**嵌入型**图片像字符一样参与行内排版。浮动图片依附于段落，并有自己的定位坐标。

1. 选`图片格式 > 环绕文字`。**四周型**保留矩形区域，**紧密型**贴合轮廓，**穿越型**允许文字进入自定义轮廓的开放区域。

2. 点**编辑环绕顶点**。拖黑点改变路径，拖红色线段增加顶点。在**其他布局选项**设**距正文**，统一留白。

![同一图片的环绕方式](./assets/wrap-anchors.svg)

3. 打开 ¶ 并选浮动图片。必要时在`Word > 设置 > 视图`（Windows `文件 > 选项 > 显示`）启用**对象位置**标记。拖动未锁定的锚点可更换关联段落。

4. **对象随文字移动**跟随段落，**固定在页面上的位置**保持页内偏移。**位置**中的**锁定标记**可防止拖图时改换锚点，图片仍与锚定段落同页。
