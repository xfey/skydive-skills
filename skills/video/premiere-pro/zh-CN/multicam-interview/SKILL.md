---
name: premiere-pro-multicam-interview
title: "多机位序列：同步方式、音频路由与机位切换"
description: "同步源剪辑，设置音频是否跟随机位切换，并在目标序列调整切点。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["多机位", "波形同步", "切换音频", "滚动编辑"]
sources:
  - title: "在 Premiere 中创建多机位源序列 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/set-up-multi-camera-sequences-for-editing/create-a-multi-camera-source-sequence.html"
  - title: "在 Premiere Pro 中创建和编辑多机位序列 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/set-up-multi-camera-sequences-for-editing/create-and-edit-a-multi-camera-target-sequence.html"
  - title: "How to Edit and Color Grade Multi-Camera Video Edits in Adobe Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2020/1/28/how-to-color-grade-multi-camera-video-edits-in-adobe-premiere-pro"
  - title: "PR2022剪辑与包装教程-我要自学网"
    url: "https://www.51zxw.net/List.aspx?cid=1020"
---

# 多机位序列：同步方式、音频路由与机位切换

源序列对齐各机位，目标序列记录所选机位及切换位置。

1. 在**项目**选素材，执行**剪辑 > 创建多机位源序列**。共用波形选**音频**，已同步时码选**时间码**，手动标帧选**入点**。

2. 音频设置中，**摄像机 1**保留第一机位声音，**所有摄像机**纳入全部输入，**切换音频**使声音跟随画面切换。

![以共同波形为同步点](./assets/sync.svg)

3. 在**项目**中右键多机位源序列，选**从片段新建序列**。在**节目监视器 > 按钮编辑器（+）** 添加并启用**切换多机位视图**。

4. 按**空格键**播放，在主键盘按机位编号实时记录切换。停播后时间轴显示生成的剪辑点。

5. 暂停时选中片段，点其他机位可替换角度。用**滚动编辑工具**（**N**）移动切点，保持序列总时长。

![在连续音频上滚动机位切点](./assets/angle-roll.svg)
