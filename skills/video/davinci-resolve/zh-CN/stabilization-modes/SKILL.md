---
name: davinci-resolve-stabilization-modes
title: "画面稳定的运动模型与裁切限制"
description: "选择运动模型，平衡运镜平滑度、边缘裁切与校正强度。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["稳定", "透视", "相似", "平移", "摄像机锁定"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1064–1066"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1064"
---

# 画面稳定的运动模型与裁切限制

稳定器估算整段的摄影机运动。前后景运动不一致时，额外的变换自由度可能导致边缘扭曲。

1. 按 **Shift+4** 到剪辑页，选择连续镜头 → `检查器 > 视频 > 稳定`，选择模式并点击 `稳定`。硬切两侧分别分析。

2. **平移** 处理水平与垂直位移。**相似** 增加旋转和等比缩放。**透视** 还允许透视形变。

3. 直边晃动时从透视改为相似或平移并重新稳定。关闭 `缩放` 显示空边，再判断可接受的裁切量。

![平移、旋转、缩放与独立角点位移](./assets/diagram.svg)

4. 降低 `裁切比例` 允许更多裁切，**1.0** 时没有稳定空间。提高 `平滑` 可消除更多运动，修改后重新点击稳定。

5. 用 `强度` 缩放校正量。`摄像机锁定` 尝试消除全部运动并禁用裁切比例与平滑。要保留主动摇摄时关闭锁定。
