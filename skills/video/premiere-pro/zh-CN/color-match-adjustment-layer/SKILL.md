---
name: premiere-pro-color-match-adjustment-layer
title: "Lumetri 颜色匹配：比较视图与调整图层"
description: "按参考帧匹配单个剪辑，用调整图层限定统一调色的轨道和时间范围。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["颜色匹配", "比较视图", "调整图层", "Lumetri"]
sources:
  - title: "在 Premiere 中匹配镜头之间的颜色 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/add-color-effects/match-color-between-shots.html"
  - title: "Premiere 中的色彩校正工作流程 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-correction-fundamentals/color-correction-workflow.html"
  - title: "在 Premiere 中创建和编辑多个 Lumetri Color 效果 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/correct-color/color-correction-fundamentals/create-and-edit-multiple-lumetri-color-effects.html"
  - title: "在 Premiere 中创建调整图层 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/apply-video-effects/create-adjustment-layers.html"
  - title: "How to Edit and Color Grade Multi-Camera Video Edits in Adobe Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2020/1/28/how-to-color-grade-multi-camera-video-edits-in-adobe-premiere-pro"
---

# Lumetri 颜色匹配：比较视图与调整图层

在 Premiere 26.x 中，**应用匹配**改变所选剪辑的 Lumetri 设置。调整图层在自身时长内处理下方轨道的合成结果。

1. 选中播放头处的目标剪辑，在**窗口 > Lumetri 颜色**打开**色轮与匹配 > 比较视图**。要单独保存匹配结果，可先在实例菜单选**添加 Lumetri 颜色效果**。

2. 镜头比较模式下独立拖动参考帧滑块，当前播放头保持不动。并排查看全帧，或拖动水平、垂直分隔线对比局部。

![参考帧与当前帧的匹配效果](./assets/before-after.png)

3. 在**色轮与匹配**中，人像启用**面部检测**，点**应用匹配**。查看色轮和饱和度，重新匹配会覆盖上一次匹配调整。

4. 选**文件 > 新建 > 调整图层**，匹配序列尺寸。将它放在待调色剪辑上方，修剪至需要的区间。

5. 给调整图层加 **Lumetri 颜色**，统一对比度或饱和度。需保留原色的图形放在其上方，单镜曝光差异回到下方剪辑校正。

![标题放在统一调色层上方](./assets/stack.svg)
