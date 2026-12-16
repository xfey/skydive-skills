---
name: audition-plugin-manager
title: "音频插件管理器扫描与效果布局"
description: "扫描支持的格式，重新载入更新后的效果并请求兼容的声道布局。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["音频插件管理器", "VST3", "VST", "Audio Units"]
sources:
  - title: "了解如何为 Adobe Audition 添加第三方增效工具 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/adding-third-party-plug-ins.html"
  - title: "在 Audition 中编辑多声道文件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/importing-recording-and-playing/multichannel-audio-workflow.html"
  - title: "在 Audition 中使用效果控件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/effects-controls.html"
---

# 音频插件管理器扫描与效果布局

两平台都支持 VST 与 VST3，macOS 还支持 Audio Units。搜索路径与效果声道布局分别设置。

1. 关闭正在使用这些效果的会话，选择`效果 > 音频插件管理器`。

2. 在 **VST 增效工具文件夹**中点**添加**指定传统 VST 文件夹，或用**默认**选择标准路径。VST3 使用自己的标准目录。

![VST 文件夹 · 仅传统 VST 路径 · 扫描 · 启用有效效果 · 效果组 · 选择声道布局](./assets/diagram.svg)

3. 在**可用的增效工具**中点**扫描增效工具**。更新后选**重新扫描现有的增效工具**。标为**不工作**时点**重新加载**。

4. 用**启用**控制菜单可见性，点**确定**。重新打开会话，在效果组插槽插入插件。

5. 用效果窗口中的**声道映射编辑器**请求支持的输入布局。立体声处理器可只处理多声道素材中的一对声道。
