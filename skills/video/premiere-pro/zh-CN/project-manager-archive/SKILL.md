---
name: premiere-pro-project-manager-archive
title: "用项目管理器整合定剪并保留返修余量"
description: "简化交接副本，平展已定机位，仅转码用到的素材并保留头尾余量。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["项目管理器", "归档", "转码", "手柄", "简化序列"]
sources:
  - title: "在 Premiere 中简化序列 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-sequence/simplify-sequence.html"
  - title: "整合和存档 Premiere 项目 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/organize-media/create-projects/consolidate-and-archive-projects.html"
  - title: "Premiere 中的对象蒙版 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/work-with-masks/object-masking.html"
  - title: "在 Premiere 中将片段替换为 After Effects 合成 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/use-premiere-with-other-apps/working-with-other-adobe-applications/replace-clips-with-a-dynamically-linked-after-effects-composition.html"
---

# 用项目管理器整合定剪并保留返修余量

25 fps 项目每侧多留 50 帧，交接后每个剪辑边缘最多还能调整两秒。

1. 选定剪序列，执行**序列 > 简化序列**，在对话框中，机位已定才勾**平展多机位片段**。
2. 保留调色备注标记。若轨道编号代表不同用途，取消勾选**关闭视频轨道上的垂直间隙**。点**简化**，核对副本与原版总时长。

![整理交接副本](./assets/handoff.svg)

3. 打开**文件 > 项目管理器**，勾交接序列和需要的嵌套源序列。选**整合与转码**，**来源**选**个体剪辑**，再选合适的 QuickTime 中间编码预设。
4. 勾**排除未使用的剪辑**，将**包含手柄**设为 **50**。点**浏览**指定新目录，核对**磁盘空间**估算后点**确定**。原片边界不足时只保留实际余量。
5. 打开归档项目，按 **N** 试滚动几帧。另行打包动态链接的 .aep 及其依赖素材。对象蒙版离线时，在重开项目后选**定位**或**还原所有蒙版**。

![两端各保留两秒余量](./assets/handles.svg)
