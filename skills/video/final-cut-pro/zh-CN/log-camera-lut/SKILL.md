---
name: final-cut-pro-log-camera-lut
title: "摄像机 LUT 与 Log 转 Rec. 709 调色"
description: "在源端还原 Log，在 SDR 项目中调整转换后的画面。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["摄像机 LUT", "Log", "Rec. 709"]
sources:
  - title: "Apple · 应用 LUT"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver24f966423/mac"
  - title: "Apple · 使用广色域 HDR 颜色处理"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver1cd9629a5/mac"
  - title: "Apple · 更改片段效果顺序"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver761c7810/mac"
---

# 摄像机 LUT 与 Log 转 Rec. 709 调色

摄像机 LUT 先于片段效果处理输入。导入时 Final Cut Pro 可能已依据元数据自动选用。

1. 选中项目并按 **⌘J**。在“修改”中确认此 SDR 工作流程的项目色彩空间为“标准 - Rec. 709”。

2. 选中浏览器源片段。在“信息检查器 > 设置 > 摄像机 LUT”查看已识别的转换，再决定是否添加效果。

![只做一次技术转换，Log 源、摄像机 LUT、色轮、Rec. 709](./assets/diagram.svg)

3. 根据源伽马和色域选择录制配置。摄像机 LUT 会影响该源片段的各处使用。若用单独的技术 LUT 转换，在此选“无”。

4. 按 **⌘7** 打开观测仪。在颜色检查器（**⌘6**）选“添加校正 > 色轮”，调整平衡、黑位和高光。若输入转换已削去细节，需更换转换方式。

5. 后续风格 LUT 应接收 Rec. 709 输入。再次进行 Log 转换会叠加对比和饱和度。
