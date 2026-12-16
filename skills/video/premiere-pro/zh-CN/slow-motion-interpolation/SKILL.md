---
name: premiere-pro-slow-motion-interpolation
title: "速度与持续时间：帧采样、帧混合与光流"
description: "计算逐帧对应的播放速度，为恒定变速选择时间插值方式。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["速度/持续时间", "光流法", "帧采样", "升格", "慢动作"]
sources:
  - title: "在 Premiere 中更改剪辑速度和持续时间 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-speed/change-clip-speed-using-the-speedduration-option.html"
  - title: "在 Premiere 中应用时间插值方法 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/change-clip-speed/apply-time-interpolation-methods-to-adjust-clip-speed.html"
  - title: "在 Premiere 中更改剪辑帧速率 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/modify-clip-properties/change-the-frame-rate-of-a-clip.html"
  - title: "在 Premiere 中渲染序列片段 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/render-and-export/render-sequences-for-playback/render-a-section-of-a-sequence.html"
  - title: "Slow Motion, Speed Ramps and Freeze Frames | Premiere Pro Tutorial — Premiere Gal"
    url: "https://premieregal.com/blog/2018/3/28/slow-motion-speed-ramps-and-freeze-frames-premiere-pro-tutorial"
---

# 速度与持续时间：帧采样、帧混合与光流

每个源帧只显示一次时，速度百分比 = 序列帧率 ÷ 解释后的源帧率 × 100%。60 fps 素材放入 24 fps 序列时为 40%。

1. 选时间轴剪辑按 **Cmd+R**（Windows **Ctrl+R**），打开**剪辑 > 速度/持续时间**。速度与时长链接时，新时长 = 原时长 ÷ 速度倍率。2 秒素材以 40% 播放变为 5 秒。

2. 启用**波纹编辑（移动后续剪辑）** 可联动后续素材。**时间插值 > 帧采样**通过重复或跳过完整帧变速。

![120 帧原片的两种时长](./assets/duration.svg)

3. **帧混合**叠加相邻帧，可能产生重影。**光流**估计运动并生成中间帧，遮挡边缘可能扭曲。

4. 用 **I / O** 标出变速区间，选**序列 > 渲染入点到出点**。用 **← / →** 逐帧对比重复帧、混合帧与合成边缘。

5. **修改 > 解释素材**会改变各处引用的源帧率。若已按序列帧率解释，保持剪辑速度 100% 即可逐帧对应。

![半速播放时的四帧输出](./assets/sampling.svg)
