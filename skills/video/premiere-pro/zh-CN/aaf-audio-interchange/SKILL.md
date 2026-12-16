---
name: premiere-pro-aaf-audio-interchange
title: "AAF 导出：单声道拆分、音频文件与过渡帧"
description: "配置 AAF 链接或渲染音频，保留无效果副本并设置混音修剪余量。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["AAF", "Pro Tools", "Broadcast Wave", "过渡帧", "单声道"]
sources:
  - title: "在 Premiere 中导出 AAF 文件"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/export-aaf-files.html"
---

# AAF 导出：单声道拆分、音频文件与过渡帧

AAF 可引用现有媒体或封装新渲染的音频。不支持合并剪辑，需改用原始分量。

1. 选中序列，执行**文件 > 导出 > AAF**。关闭**拆分为单声道**会链接原音频并保留声道布局。**使用磁带源（如存在）** 可提供重链卷名。

2. 启用**拆分为单声道**渲染单声道轨，立体声拆为左右两路。按接收工程设**采样率**和**每采样位数**，常用 48 kHz、24 位。

3. **渲染音频剪辑效果**将处理固化进文件。**包含无效果的剪辑副本**会在独立轨道提供干声。

![渲染音频与修剪余量](./assets/controls.svg)

4. 在**文件**中选**单独音频**生成随附文件夹，或用**嵌入音频**生成单文件。Windows 上嵌入式 AAF 超过 2 GB 会导出失败。**Broadcast Wave** 可携带 iXML 元数据。

5. 在**渲染**中选**复制完整音频文件**或**修剪音频文件**。修剪时**过渡帧**指定每端额外帧数。24 fps 下填 48，源余量充足时每侧保留两秒。
