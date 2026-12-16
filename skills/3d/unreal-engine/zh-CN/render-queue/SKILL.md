---
name: unreal-engine-render-queue
title: "影片渲染队列作业、预设与输出路径"
description: "用可复用设置排队渲染关卡序列，为各帧生成独立文件名。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["影视", "Movie Render Queue", "Output", "Console Variables"]
sources:
  - title: "Epic Games · 虚幻引擎的影片渲染管线"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/movie-render-pipeline-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎过场动画渲染设置与格式"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/cinematic-render-settings-and-formats-in-unreal-engine?application_version=5.6"
---

# 影片渲染队列作业、预设与输出路径

**编辑 → 插件 → Movie Render Queue → 重启 → 窗口 → 过场动画 → 影片渲染队列**

用可复用设置排队渲染关卡序列，为各帧生成独立文件名。

- 点击**+渲染**选择关卡序列。确认作业的地图与序列，展开作业可包含或排除单个镜头。

- 点击设置列的**未保存配置**进入预设编辑器。在输出中设置目录、分辨率、覆盖帧率与播放范围。

- 使用 `{sequence_name}/{shot_name}/{render_pass}.{frame_number}` 分开输出。设置帧编号补零位数以保持文件排序。

![队列 / 作业 · 范围 / 帧 · 输出 / 文件](./assets/controls.svg)

- 用**+设置 → 控制台变量**添加作业覆盖。分别输入变量名与数值，MRQ渲染后恢复原值。

- 保存配置为预设并接受。**本地渲染**使用当前编辑器进程，**远程渲染**默认启动另一进程并读取已保存资产。

- 这些控件位于预设编辑器。提供**影片渲染图表（测试版）**的版本可用配置旁的箭头选择预设工作流。
