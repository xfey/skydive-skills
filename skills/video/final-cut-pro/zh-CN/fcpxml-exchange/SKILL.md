---
name: final-cut-pro-fcpxml-exchange
title: "FCPXML 版本、元数据与往返交换"
description: "按接收应用选择交换范围、元数据视图和 XML 版本。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["FCPXML", "fcpxmld", "元数据视图"]
sources:
  - title: "Apple · 使用 XML 传输项目"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verdbd66ae/mac"
  - title: "Apple · 修改元数据视图"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver397297af/mac"
  - title: "Apple · 将片段重新链接到媒体文件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver26f5c8c9/mac"
---

# FCPXML 版本、元数据与往返交换

FCPXML 描述媒体引用和剪辑决定。接收端仍需访问实际媒体。

1. 交换一条时间线时选项目，需要更大范围时选事件或资源库。选取“文件 > 导出 XML”。

2. 选择包含接收端所读字段的“元数据视图”。需要额外字段时先在信息检查器中建立自定义视图。

![项目交换，Final Cut Pro、接收应用、FCPXML 与媒体路径、回传 XML](./assets/diagram.svg)

3. 选择两端都支持的最新 XML 版本。可选当前版本及之前两个版本。1.10 及以上用 **.fcpxmld** 捆绑包，支持跟踪与电影效果数据。

4. 传递完整捆绑包并保留媒体路径。回传时用“文件 > 导入 > XML”，根目录改变时用“文件 > 重新链接文件 > 原始媒体”。

5. 对照参考影片核对起始时间码、帧速率、变速和复合片段边界。接收端不支持的插件镜头需单独渲染。
