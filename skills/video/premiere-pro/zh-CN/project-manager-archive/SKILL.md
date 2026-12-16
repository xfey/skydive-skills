---
name: premiere-pro-project-manager-archive
title: "项目管理器：收集文件、整合转码与手柄"
description: "在完整复制与修剪转码间选择，简化序列结构并保留源素材余量。"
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

# 项目管理器：收集文件、整合转码与手柄

**简化序列**调整副本的剪辑结构。**项目管理器**决定新项目包含哪些媒体。

1. 需要简化副本时选**序列 > 简化序列**。**平展多机位片段**会把可切换的机位替换成已选角度的源剪辑。

2. 若要保留轨道分配，取消勾选**关闭视频轨道上的垂直间隙**，点**简化**。在**文件 > 项目管理器**选序列及需要的嵌套源序列。

![整理交接副本](./assets/handoff.svg)

3. **收集文件并复制到新位置**复制完整文件。**整合与转码**可修剪支持的媒体，选**来源 > 个体剪辑**按各剪辑属性转码。

4. 勾**排除未使用的剪辑**。转码时**包含手柄**指定每端额外帧数，受原片边界限制。25 fps 下填 50，每端最多保留两秒。

5. 点**浏览**指定目录，在**磁盘空间**查看估算后点**确定**。动态链接的 After Effects 项目及其依赖素材需另行打包。

![两端各保留两秒余量](./assets/handles.svg)
