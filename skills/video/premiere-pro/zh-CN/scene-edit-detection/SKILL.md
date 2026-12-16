---
name: premiere-pro-scene-edit-detection
title: "场景编辑检测：剪辑标记、切点与子剪辑"
description: "将检测到的镜头边界输出为审阅标记、时间轴切点或子剪辑素材箱。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["场景编辑检测", "母版", "子剪辑", "标记"]
sources:
  - title: "使用 Premiere 中的场景编辑检测来检测编辑点 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-sequence/detect-edit-points-using-scene-edit-detection.html"
  - title: "Premiere 键盘快捷键 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 场景编辑检测：剪辑标记、切点与子剪辑

检测依据时间轴剪辑内部的画面变化判断边界。输出选项决定是否切开时间轴剪辑。

1. 右键时间轴剪辑选**场景编辑检测**。仅勾**在每个检测到的剪切点创建片段标记**，点**分析**，可保留完整剪辑。

2. 用 **← / →** 逐帧查看可疑标记。若前后构图几乎不变，中间只有一帧发白，多半是闪光。另记下叠化附近的漏检。

![闪光造成两个误切点](./assets/flash.svg)

3. 手动添加切点时只定位视频轨，在确认处按 **Cmd+K**（Windows **Ctrl+K**）。若自动切割时要保留连续音频，分析前先右键**取消链接**。

4. 重新对画面运行检测，勾**在每个检测到的剪切点应用剪切**。这一步会重新分析画面，第一轮删除的标记不会排除第二轮误切。

5. 误切处前后源帧连续时，右键选**连接贯穿编辑**。需要镜头库时，可在分析时勾**根据每个检测到的剪切点创建子片段素材箱**。

![选择检测结果](./assets/outputs.svg)
