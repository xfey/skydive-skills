---
name: cinema-4d-effector-stack
title: "简易、随机与延迟效果器的计算顺序"
description: "先施加可控偏移，再打散排列，最后平滑合成后的运动。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["运动图形", "效果器", "简易", "随机", "延迟"]
sources:
  - title: "Cinema 4D 2026 · Cloner Object · Effectors"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_CLONER-ID_MG_MOTIONGENERATOR_GROUP_EFFECTORS.html"
  - title: "Cinema 4D 2026 · Plain · Parameter"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEPLAIN-ID_MG_BASEEFFECTOR_GROUPPARAMETER.html"
  - title: "Cinema 4D 2026 · Randomize · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OERANDOMIZE-ID_MG_BASEEFFECTOR_GROUPEFFECTOR.html"
  - title: "Cinema 4D 2026 · Delay · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEDELAY-MGDELAYEFFECTOR_GROUPEFFECTOR.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 简易、随机与延迟效果器的计算顺序

先施加可控偏移，再打散排列，最后平滑合成后的运动。

- 先选克隆，再用**运动图形 → 效果器 → 简易**自动关联。也可拖入**克隆 → 效果器**列表，按从上到下的顺序计算。

- 在**简易 → 参数**启用位置，Y 设 100 cm。域满值时，列表强度 50% × 效果器强度 60% 得 30 cm。**克隆 → 变换**设置共同基准。

![简易 (P.Y +100 cm) → 随机 (种子) → 延迟 (弹簧)](./assets/controls.svg)

- 加入**随机**，固定种子可重现偏移。用噪波和动画速度生成连续变化。关闭无需变化的缩放或旋转通道。

- 把**延迟**放末尾处理两者。**平均**匀速混合，**混合**先快后慢，**弹簧**产生过冲。重排后从头播放。
