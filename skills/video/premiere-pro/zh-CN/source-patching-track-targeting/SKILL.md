---
name: premiere-pro-source-patching-track-targeting
title: "源修补与轨道定位：写入路由、导航与匹配帧"
description: "分别设置源分量的写入位置与查找剪辑点、匹配帧所用的轨道。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["源修补", "轨道定位", "匹配帧", "插入"]
sources:
  - title: "在 Premiere 中使用源修补将媒体添加到时间线"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/intro-to-editing/add-media-to-the-timeline-using-source-patching.html"
  - title: "在 Premiere 中使用轨道定位"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/intro-to-editing/work-with-clips-on-the-timeline-using-track-targeting.html"
  - title: "在 Premiere 中匹配帧"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/render-sequences-for-playback/match-a-frame-with-its-source.html"
---

# 源修补与轨道定位：写入路由、导航与匹配帧

两列 V1/A1 功能不同。左列表示已加载的源分量，右列指定序列命令作用的轨道。

1. 双击项目剪辑载入**源监视器**，按 **I / O** 定范围。可用源修补按钮随素材的声画分量变化。

2. 上下拖动左列按钮改变去向，单击可停用分量。仅写入画面时，将源 V1 拖到相应视频行，关闭所有源音频修补。

3. 按 **,** 插入或 **.** 覆盖。两者都按源修补写入。**同步锁定**决定其他哪些轨道随插入移位。

![源写入与序列命令](./assets/controls.svg)

4. 按 **Shift+3** 切到时间轴，启用右列目标轨。**↑ / ↓** 在目标轨剪辑点间跳转。只定位相关轨道可跳过其他切点。

5. 按 **F** 匹配帧。定位多条视频轨时，使用播放头处最上方的目标剪辑。关闭上层定位即可查找下层。
