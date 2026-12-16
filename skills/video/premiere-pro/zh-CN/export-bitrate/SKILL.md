---
name: premiere-pro-export-bitrate
title: "H.264 与 HEVC 导出：比特率、编码遍数与关键帧间隔"
description: "估算文件大小，选择码率控制方式，区分硬件编码与渲染品质选项。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["H.264", "HEVC", "VBR", "CBR", "比特率"]
sources:
  - title: "Premiere 导出设置参考"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/overview-of-export-settings.html"
  - title: "Premiere 视频编码设置参考"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/video-encoding-settings.html"
  - title: "Premiere 中的基本视频导出设置"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/export-files/basic-video-settings.html"
---

# H.264 与 HEVC 导出：比特率、编码遍数与关键帧间隔

目标比特率决定单位时间的数据预算。帧大小、帧率与运动复杂度共同影响可保留的细节。

1. 按 **Cmd+M**（Windows **Ctrl+M**），在**媒体文件 > 格式**选 H.264 或 HEVC。展开**视频 > 更多**。**匹配源**沿用格式支持的序列尺寸与帧率。

2. 在**编码设置 > 性能**中，**硬件编码**使用可用的硬件编码器。所需配置文件或编码遍数不可用时切到**软件编码**。

3. 在**比特率设置**中，**CBR** 保持稳定码率，**VBR** 按画面复杂度分配。**VBR，2 次**先分析再编码，耗时高于一次编码。

![不同复杂度下的码率控制](./assets/controls.svg)

4. 估算 MB =（目标视频 Mbps + 音频 kbps ÷ 1000）× 秒数 ÷ 8。**最大比特率**限制突发码率。封装开销和可变码率会影响实际大小。

5. **关键帧间隔**以帧计，用帧率乘间隔秒数。**使用最高渲染品质**侧重缩放质量，**以最大深度渲染**侧重处理精度。
