---
name: premiere-pro-transition-handles
title: "视频过渡：源帧余量、对齐与默认持续时间"
description: "按过渡位置计算两侧所需的额外源帧，避免边缘重复帧。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["过渡余量", "溶解", "对齐方式", "默认过渡"]
sources:
  - title: "在 Premiere 中使用片段手柄创建视频转场"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/apply-video-transitions/video-transitions-using-clip-handles.html"
  - title: "Premiere 中的片段手柄设置"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/apply-video-transitions/clip-handles-settings.html"
  - title: "在 Premiere 中设置并应用默认过渡"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/apply-video-transitions/set-and-apply-default-transitions.html"
  - title: "在 Premiere 中对齐和重新定位过渡"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/apply-video-transitions/align-transitions.html"
---

# 视频过渡：源帧余量、对齐与默认持续时间

双侧过渡需要前后画面重叠。余量是位于可见剪辑点之外的未用源帧。

1. 按 **Shift+7** 在**效果**中右键视频过渡，选**将所选过渡设置为默认过渡**。选剪辑点按 **Cmd+D**（Windows **Ctrl+D**）应用。

2. 在 **Premiere > 设置 > 时间轴**（Windows **编辑 > 首选项 > 时间轴**）设**视频过渡默认持续时间**。双击已有过渡只改该实例。

3. 按 **Shift+5** 在**效果控件**设**对齐方式**。20 帧**居中于剪切点**需要后段入点前 10 帧和前段出点后 10 帧。

![20 帧过渡的源帧余量](./assets/controls.svg)

4. **开始于剪切点**所需余量全部在前段出点后，**结束于剪切点**则全在后段入点前。在独立边缘放单侧溶解可淡到下层。

5. 斜线表示重复帧。可缩短或平移过渡，也可向内修剪源边界腾出更多余量。
