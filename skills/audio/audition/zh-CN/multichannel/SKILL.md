---
name: audition-multichannel
title: "多声道导入与源声道路由"
description: "合并或拆分导入多个声道，重设单独的源声道及效果输入。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["源声道路由", "声道映射编辑器", "多声道"]
sources:
  - title: "在 Audition 中编辑多声道文件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/importing-recording-and-playing/multichannel-audio-workflow.html"
  - title: "在 Audition 中保存和导出音频文件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/saving-and-exporting/saving-exporting-files1.html"
---

# 多声道导入与源声道路由

文件声道、剪辑声道和效果输入分别路由。Audition 支持最多 32 声道的文件。

1. 从**文件**面板拖入多轨，默认所有声道组成一个剪辑。展开文件条目可只拖入选定声道。

2. 按住 **Option**（Alt）拖动可把声道或声道组拆到不同轨道。按住 **⌘⌥**（Ctrl+Alt）可按目标轨道布局分配声道。

![默认拖入 · 一个多声道剪辑 · Option 或 Alt · 拆分到不同轨道 · 源声道路由 · 交换输入声道](./assets/diagram.svg)

3. 选中已放置的剪辑，打开`属性 > 源声道路由`。改选单选按钮即可替换源声道，剪辑声道数保持不变。

4. 在效果窗口打开**声道映射编辑器 > 请求布局**。选择单声道、立体声、5.1 或支持的自定义布局，分配处理器的输入与返回。

5. 要生成独立文件，在波形中选`编辑 > 将通道提取到单声道文件`。各文件自动打开，文件名附带声道名。
