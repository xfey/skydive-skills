---
name: after-effects-transparent-video-export
title: "透明视频导出：ProRes 4444 与 VP9 WebM"
description: "同时渲染 RGB 与 Alpha，修正预乘解释错误，在 Shutter Encoder 转码时保留透明度。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["ProRes 4444", "透明通道", "直接 Alpha", "WebM", "VP9"]
sources:
  - title: "在 After Effects CC 中进行渲染和导出的基础知识"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/render-and-export/basics-of-rendering-and-exporting/basics-rendering-exporting.html"
  - title: "在 After Effects 中导入和解释素材项目"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-footage-items/import-and-interpret-footage-items/importing-interpreting-footage-items.html"
  - title: "Shutter Encoder • VP9 and Enable alpha"
    url: "https://www.shutterencoder.com/documentation/"
---

# 透明视频导出：ProRes 4444 与 VP9 WebM

黑色合成预览容易掩盖实底和边缘偏色。用明暗两块纯色背景检查。

1. 隐藏背景层，点合成面板的 **切换透明网格**。选 `合成 > 添加到渲染队列`（**Cmd+M**，Windows **Ctrl+M**）。

2. 点 **输出模块** 模板名，选 **格式 > QuickTime**，再选 **格式选项 > 视频编解码器 > Apple ProRes 4444**。422 系列不带 Alpha。

![透明通道交付、透明背景、4444 母版、WebM 叠底](./assets/diagram.svg)

3. 设 **通道 > RGB + Alpha、颜色 > 直接（无遮罩）**，深度应有 **+**。指定 **输出到**，点 **渲染**。

4. 把 MOV 导回合成，在亮底和暗底上查看。若有色边，打开 `文件 > 解释素材 > 主要`。此母版用 **直接 - 无遮罩**。预乘素材则选 **预乘 - 有彩色遮罩** 并指定实际底色。

5. 要交 WebM，在独立软件 **Shutter Encoder** 载入 MOV，选 **VP9** 和 **.webm**，勾选 **Advanced features > Enable alpha**，点 **Start function**。用目标浏览器在有色网页上播放，确认解码器支持透明度。

![暗边  /  正确解释 Alpha](./assets/preview.png)
