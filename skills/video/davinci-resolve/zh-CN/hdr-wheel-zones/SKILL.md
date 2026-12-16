---
name: davinci-resolve-hdr-wheel-zones
title: "HDR 色轮的区域边界与衰减"
description: "依据输入直方图按光圈档位划分暗部与亮部范围，并调整重叠区的过渡。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["HDR", "区域", "曝光", "衰减"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3077–3100"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3077"
---

# HDR 色轮的区域边界与衰减

HDR 调色面板可处理 SDR 和 HDR。区域图以 **18% 灰为 0 档**，相差一档对应光量加倍或减半。

1. 按 **Shift+6** 到调色页，打开 `HDR 调色` 的色轮与区域图。用 **全局** 调整整体曝光。点击区域范围图标，黑底上保留彩色的部分为受影响像素。

2. **最大范围** 从边界往暗部起效，默认 Shadow 从 **+1** 档往下。**最小范围** 往亮部起效，Light 从 **−1** 档往上。

3. 对照输入直方图拖动边界。若镜面高光区的起点超过最高亮度的有效像素，调整该色轮不会生效。

![阴影与亮部在中灰前后各一档内重叠](./assets/diagram.svg)

4. 增大 `衰减`（Falloff）使过渡柔和，**0** 表示突变。观察波形图，分别调整区域的曝光与饱和度。

5. 隐藏区域只收起对应色轮。要让该调整退出渲染，在区域侧栏停用该区域。
