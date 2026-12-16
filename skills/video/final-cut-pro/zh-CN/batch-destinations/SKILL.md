---
name: final-cut-pro-batch-destinations
title: "批量共享与目的位置捆绑包"
description: "为多个源项目同时生成多种交付格式。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["批量共享", "捆绑包", "目的位置"]
sources:
  - title: "Apple · 批量共享"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verd4e0cf686/mac"
  - title: "Apple · 创建共享目的位置"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver9fd008a21/mac"
  - title: "Apple · 捆绑包目的位置"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verd8bed3071/mac"
  - title: "Larry Jordan · Batch Export"
    url: "https://larryjordan.com/articles/final-cut-pro-x-10-4-4-batch-export/"
---

# 批量共享与目的位置捆绑包

批量共享指定多个输入，捆绑包为每个输入指定多个输出。

1. 按 **⌘,** 打开“Final Cut Pro > 设置 > 目的位置”。选“添加目的位置”并连按“捆绑包”，将所需目的位置拖入其中。

2. 分别设置各目的位置。若希望 **⌘E** 调用该捆绑包，按住 **⌃** 点按捆绑包并选“设为默认”。

![三个输入 × 两个目的位置，项目、母版、审片版](./assets/diagram.svg)

3. 在浏览器中同时选择多个项目或多个片段。用“文件 > 共享”选择捆绑包。三个项目搭配两个目的位置会生成六份输出。

4. 若帧速率、帧大小或角色设置不同，共用控制可能不可用。提交批次前到各项目的时间线索引设定启用的角色与字幕语言。
