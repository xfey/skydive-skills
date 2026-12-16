---
name: capture-one-recipe-destinations
title: "跨配方令牌、子文件夹与水印"
description: "共用令牌提供可复用的值，每个配方仍独立设置根目录、命名格式和水印。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["跨配方令牌", "配方名称", "作业名称", "水印", "Cross Recipe Tokens", "Recipe Name", "Job Name", "Watermark"]
sources:
  - title: "Cross Recipe Tokens tool"
    url: "https://support.captureone.com/hc/en-us/articles/4406101439633-Cross-Recipe-Tokens-tool"
  - title: "Tokens and their definitions"
    url: "https://support.captureone.com/hc/en-us/articles/360002578618-Tokens-and-their-definitions"
  - title: "Watermark tool"
    url: "https://support.captureone.com/hc/en-us/articles/360021063278-Watermark-tool"
---

# 跨配方令牌、子文件夹与水印

共用令牌提供可复用的值，每个配方仍独立设置根目录、命名格式和水印。

1. 在**导出 > 跨配方令牌**填写**子文件夹**与**作业名称**。逐一高亮配方，需集中输出时把**位置 > 文件夹**设为同一根目录。

2. 在**位置 > 子文件夹 > …**插入 **[子文件夹]/[配方名称]**。令牌间输入斜杠建立下级目录。用**示例**查看完整路径。

![文件夹 (Output) · 子文件夹 (作业 → 配方) · 命名 (作业_IMG_01)](./assets/controls.svg)

3. 在**命名 > 格式**设 **[作业名称]_[图像名称]**。同一原片多个变体写入同一目录时追加计数器。

4. 在**水印 > 类型**选**文本**插入令牌，或选**图像**载入透明图。调整缩放、不透明度和偏移。无水印配方设为**无**，分别预览。
