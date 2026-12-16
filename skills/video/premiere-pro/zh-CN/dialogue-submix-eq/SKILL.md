---
name: premiere-pro-dialogue-submix-eq
title: "音轨混合器：子混音路由、参数均衡器与触摸自动化"
description: "让多条音轨共用均衡器，分别自动控制单轨或整组电平。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["音轨混合器", "子混音", "参数均衡器", "触摸", "自动化"]
sources:
  - title: "在 Premiere 中创建子混音 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/advanced-audio-techniques/create-a-submix.html"
  - title: "使用“音轨混音器”应用效果 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/apply-effects-using-audio-track-mixer.html"
  - title: "在 Premiere 中应用音频效果 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/audio-effects-library.html"
  - title: "Premiere 中音轨混音器自动化模式 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/audio-track-mixer-automation-modes.html"
  - title: "在 Adobe Premiere 中将音频效果设置为推子前或推子后"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/apply-audio-effects/designate-a-track-effect-as-pre-fade-or-post-fade.html"
---

# 音轨混合器：子混音路由、参数均衡器与触摸自动化

子混音在混合轨之前汇总输入。插入效果处理合并后的信号，推子控制整组电平。

1. 选**序列 > 添加轨道**，添加一条立体声音频子混音轨。按 **Shift+6** 打开**音轨混合器**，将子混音命名为 DX。

2. 把参与编组的轨道**输出**设为 DX，再将 DX 送到**混合**。直接送到**混合**的轨道绕过 DX。用发送可保留直接输出并另建并行通路。

![两轨经子混音，一轨直出](./assets/bus.svg)

3. 点**显示/隐藏效果和发送**。在 DX 第一个效果槽选**滤波器和均衡器 > 参数均衡器**，双击效果名。右键插入效果，选**渐变前**可在推子前处理，选**渐变后**则接收推子自动化后的电平。

4. 用 **HP** 的截止频率和斜率削弱低频轰鸣，例如 **75 Hz、12 dB/倍频程**。钟形滤波设中心频率、增益与 **Q**，Q 越高，影响频带越窄。

5. 在单轨或子混音上选**触摸**。播放时移动推子写入电平变化，松手后回到原自动化曲线。**读取**仅回放已有曲线。

![高通与轻微钟形衰减](./assets/eq.svg)
