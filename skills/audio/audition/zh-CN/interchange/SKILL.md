---
name: audition-interchange
title: "OMF 手柄、FCP XML 与 AAF 交换"
description: "根据接收应用支持的格式打包时间线编辑与源媒体。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["OMF", "FCP XML", "AAF", "手柄"]
sources:
  - title: "在 Audition 中创建、打开或导入音频文件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/importing-recording-and-playing/creating-opening-files.html"
  - title: "在 Audition 中保存和导出音频文件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/saving-and-exporting/saving-exporting-files1.html"
  - title: "在 Premiere 中导出 AAF 文件 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/export-aaf-files.html"
---

# OMF 手柄、FCP XML 与 AAF 交换

交换文件可传递剪辑位置，但混合器设置可能丢失。声音依赖路由或效果时，应附上渲染分轨。

1. 在 Audition 用`文件 > 打开`读取 OMF、Premiere 序列 XML 或 Final Cut Pro 交换 XML。接收端须能访问引用媒体。

2. 多轨中选`文件 > 导出 > OMF`。**封装式**将媒体写入 OMF，文件上限 2 GB。**引用的媒体**把音频放在 OMF 旁。

![OMF · 封装或引用 · 修剪媒体 · 两端保留手柄 · XML · 时间线引用](./assets/diagram.svg)

3. 在**媒体选项**选完整源文件或修剪版。**手柄时长**为修剪边缘补充音频，方便后续淡化。用**警告**查看被省略的元素。

4. `文件 > 导出 > FCP XML 交换格式`可复制关联文件。此导出将剪辑转为单声道，排除重叠、效果、总线、发送和大多数自动化。

5. 需要 **AAF** 时，在 Premiere 打开源序列并选`文件 > 导出 > AAF`。选择嵌入或分离音频，修剪时设手柄帧。与 Audition 交换用 OMF 或支持的 XML。
