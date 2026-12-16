---
name: logic-pro-bounce-project
title: "项目或部分并轨的格式与循环尾音"
description: "设定渲染范围，选择离线或实时处理，并分别处理循环素材和母带尾音。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["并轨", "PCM", "假噪声", "实时"]
sources:
  - title: "Apple · Logic Pro · 将项目并轨到音频文件"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp785a41c3/mac"
  - title: "Apple · Logic Pro · “未压缩”并轨选项"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb7e35135/mac"
  - title: "Apple · Logic Pro · 关于添加假噪声算法"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp44da971f/mac"
---

# 项目或部分并轨的格式与循环尾音

项目并轨渲染主输出及其插入效果和自动化。要并轨其他输出，点按相应输出通道条的并轨按钮。

1. 局部并轨先设循环，整个项目则关闭循环并取消片段选择。按 **⌘B**（`文件 > 并轨 > 项目或部分`）查看开始与结束。

2. 需要 WAVE 或 AIFF 时选未压缩的 PCM，指定采样速率与分辨率。选交错格式生成单个立体声文件。可同时勾选其他目的位置生成压缩副本。

3. 内部音频和乐器可选“离线”。通过辅助通道返回的外部合成器音频或实时硬件插入选“实时”。

![第二轮收录上一轮尾音](./assets/diagram.svg)

4. “包括音频结尾”会为衰减延长终点。固定长度无缝循环可选“并轨第二次循环播放”，让上一轮的反射声出现在开头。

5. 选择“正常化 > 关”保留母带增益。最终降低整数位深（例如 24 位转 16 位）时只添加一次假噪声，前级已添加则关闭。
