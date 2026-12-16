---
name: after-effects-resume-image-sequence
title: "图像序列：帧编号、断点续渲与帧速率解释"
description: "跳过已完成的文件，补齐缺帧，导入后匹配序列帧速率。"
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["跳过现有文件", "PNG 序列", "渲染队列", "帧速率"]
sources:
  - title: "在 After Effects CC 中进行渲染和导出的基础知识"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/render-and-export/basics-of-rendering-and-exporting/basics-rendering-exporting.html"
  - title: "在 After Effects 中导入和解释素材项目"
    url: "https://helpx.adobe.com/cn/after-effects/desktop/work-with-footage-items/import-and-interpret-footage-items/importing-interpreting-footage-items.html"
---

# 图像序列：帧编号、断点续渲与帧速率解释

长镜头先输出带编号的独立图片，中断后就能按帧补齐。

1. 按 **Cmd+M**（Windows **Ctrl+M**）把合成送进渲染队列。点 **输出模块**，选 **PNG 序列**，需透明时选 **RGB + Alpha**。

2. 将 **输出到** 指向空镜头文件夹，文件名用 `shot_[#####].png`。保存含队列设置的项目，再渲染。

![序列修复、001–003、缺少 004、005–007](./assets/diagram.svg)

3. 中断后检查最后写入的图像，将损坏帧移到别处。按 **Cmd+D**（Windows **Ctrl+D**）复制原队列项，若路径被改名，恢复原路径。

4. 在 **渲染设置** 勾选 **跳过现有文件**。起始编号、帧速率、时间范围和命名格式均与原来一致。渲染补齐缺帧。已经存在的旧版画面同样会被跳过。

5. 导入首帧时勾选 **PNG 序列**。在 `文件 > 解释素材 > 主要` 将 **匹配帧速率** 设为源帧速率。放入同规格合成，补回原音频，再输出影片。
