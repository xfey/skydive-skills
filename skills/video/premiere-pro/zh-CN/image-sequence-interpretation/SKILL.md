---
name: premiere-pro-image-sequence-interpretation
title: "图像序列与解释素材：时基和源帧率"
description: "将连续编号的静帧导为视频，指定源帧率控制剪辑时长。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["图像序列", "解释素材", "帧率", "时基"]
sources:
  - title: "在 Premiere 中导入图像序列"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/import-files/import-images-as-image-sequence.html"
  - title: "在 Premiere 中更改剪辑帧速率"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/modify-clip-properties/change-the-frame-rate-of-a-clip.html"
  - title: "在 Adobe Premiere 中修改片段属性"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/modify-clip-properties/modifying-clip-properties-with-interpret-footage.html"
---

# 图像序列与解释素材：时基和源帧率

图像序列中每个编号文件对应一帧，时长秒数等于帧数除以解释后的帧率。

1. 为新导入素材打开 **Premiere > 设置 > 媒体**（Windows **编辑 > 首选项 > 媒体**），用**不确定媒体时基**指定无帧率信息素材的默认帧率。

2. 文件名使用相同前缀、相同数字位数与连续编号。按 **Cmd+I**（Windows **Ctrl+I**），只选第一张编号图片。

3. 勾**图像序列**导入，项目面板显示一个剪辑。若提前结束，从首个缺帧位置检查编号。

![同一组 120 帧在不同帧率下的时长](./assets/controls.svg)

4. 已有素材在**项目**中右键选**修改 > 解释素材**，选**采用此帧速率**并输入帧率。120 帧在 24 fps 下持续 5 秒，在 30 fps 下持续 4 秒。

5. 解释设置影响该项目项的所有引用。单独改变时间轴实例时按 **Cmd+R**（Windows **Ctrl+R**）使用**速度/持续时间**。
