---
name: premiere-pro-scene-edit-detection
title: "用场景编辑检测还原成片切点"
description: "先用标记排查误检，保留连续混音，再将单条母版拆成可独立调色的镜头。"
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

# 用场景编辑检测还原成片切点

母版里同时有硬切、闪光和叠化。一次闪光可能触发两个切点，叠化则可能漏检。

1. 在时间轴右键母版，选**场景编辑检测**。只勾**在每个检测到的剪切点创建片段标记**，点**分析**。
2. 用 **← / →** 逐帧查看可疑标记。若前后构图几乎不变，中间只有一帧发白，多半是闪光。另记下叠化附近的漏检。

![闪光造成两个误切点](./assets/flash.svg)

3. 切点少时只定位 V1，在确认的切点按 **Cmd+K**（Windows **Ctrl+K**）添加编辑。切点密集时先右键**取消链接**，保留整段混音。
4. 重新对画面运行检测，勾**在每个检测到的剪切点应用剪切**。这一步会重新分析画面，第一轮删除的标记不会排除第二轮误切。
5. 误切处前后源帧连续时，右键选**连接贯穿编辑**。需要镜头库时，可在分析时勾**根据每个检测到的剪切点创建子片段素材箱**。

![选择检测结果](./assets/outputs.svg)
