---
name: audition-surround-panner
title: "5.1 轨道声像器与发送定位"
description: "在环绕混音中定位单声道或立体声源，单独调整 5.1 发送的声像。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["轨道声像器", "5.1", "LFE", "立体声传播"]
sources:
  - title: "5.1 环绕立体声 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/video-and-surround-sound/5-1-surround-sound.html"
  - title: "如何在 Adobe Audition 中连接音频硬件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/workspace-and-setup/connecting-audio-hardware.html"
  - title: "多轨会话中的路由和 EQ 控件 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/mixing-multitrack-sessions/multitrack-routing-eq-controls.html"
---

# 5.1 轨道声像器与发送定位

轨道声像器将声音分配到各扬声器位置，音频声道映射把各位置接到物理端口。

1. 新建 **5.1** 多轨会话。在**音频声道映射**中为 L、R、C、LFE、Ls、Rs 分配对应接口输出。

2. 选`窗口 > 轨道声像器`并选择单声道或立体声轨道，也可双击轨道的环绕声图。已有 5.1 文件的各声道在波形中单独编辑。

![5.1 声场 · L · C · R · Ls · Rs · 半径 100% · 集中定位 · 半径 0% · 分散信号](./assets/diagram.svg)

3. 在图中拖动。**角度**控制方向（−90° 向左，+90° 向右）。**半径**从 0% 分散到 100% 集中。

4. **立体声传播**调声道分离度。**中置**调前方中央与左右声道的比例。**LFE** 控制低音炮发送量，**仅 LFE** 只送低音炮。

5. 在**发送**中选择 5.1 总线，双击发送槽自己的环绕声图，独立调整送往总线的声像。
