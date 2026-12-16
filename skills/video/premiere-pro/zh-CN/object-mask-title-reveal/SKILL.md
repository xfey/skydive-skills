---
name: premiere-pro-object-mask-title-reveal
title: "用对象蒙版让移动主体从标题前经过"
description: "用同步副本和跟踪的不透明度蒙版提取前景，使标题被主体自然遮挡。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["对象蒙版", "遮挡", "不透明度", "前景", "标题穿插"]
sources:
  - title: "Premiere 中的对象蒙版 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/object-masking.html"
  - title: "在 Premiere 中优化和合并蒙版 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/refining-and-combining-masks.html"
  - title: "在 Premiere 中将效果应用于现有未分配的遮罩"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/apply-effects-to-existing-unassigned-masks.html"
  - title: "在 Premiere 中跟踪蒙版 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/track-masks.html"
---

# 用对象蒙版让移动主体从标题前经过

上层副本只留下主体，下层原片保留完整背景，标题夹在两者之间。

1. 原片留在 V1。按住 **Option** 拖动（Windows **Alt** 拖动）纯视频副本到 V3，用**吸附**（**S**）对齐首尾。按 **T** 在 V2 加标题。
2. 选 V3，按 **Shift+5** 在**效果控件**选中**不透明度**。选**对象蒙版工具**，在**节目监视器**悬停到前景主体上，点高亮轮廓。

![抠出的前景位于文字上方](./assets/occlusion.svg)

3. 用 **+** 补选遗漏部分，用 **−** 剔除背景。若蒙版未分配，拖到**不透明度**下。关闭**反转**，让文字在主体以外的区域显示。
4. 从轮廓最清楚的一帧双向跟踪。提供质量选项时，硬边试**锐化**，柔边试**平滑**。在轮廓与文字相交的帧修正漏选。
5. 在交叠处开关 V3。若整幅画面重影，重新对齐 V1、V3 的源帧和缩放。若只有轮廓亮边，略收缩蒙版即可。

![标题与主体交叠处](./assets/before-after.png)
