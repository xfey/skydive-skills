---
name: premiere-pro-dialogue-submix-eq
title: "用子混音和参数均衡器集中处理双人对白"
description: "把两支话筒送入同一总线，用高通与钟形衰减清理浑浊，再用触摸自动化推一句对白。"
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
---

# 用子混音和参数均衡器集中处理双人对白

A1、A2 是同一房间录的对白。A3 是音乐，直接送往总混音。

1. 选**序列 > 添加轨道**，添加一条立体声音频子混音轨。按 **Shift+6** 打开**音轨混合器**，将子混音命名为 DX。
2. 将 A1、A2 的**输出**改为 DX。DX 和 A3 都送到**混合**。暂时拉低 DX，两个人声应一起消失，音乐仍在。

![两支话筒共用一组均衡](./assets/bus.svg)

3. 点**显示/隐藏效果和发送**。在 DX 第一个效果槽选**滤波器和均衡器 > 参数均衡器**，双击效果名。
4. 低频轰鸣先试**高通 75 Hz、12 dB/倍频程**。两人都浑浊可试钟形 **250 Hz、−2 dB、Q 1.4**。若只有 A2 闷，就把钟形衰减放在 A2。
5. 单独一句太轻时将 A1 切到**触摸**，播放时把推子抬高 2 dB。松手回到原曲线，停播后切到**读取**回放。

![高通与轻微钟形衰减](./assets/eq.svg)
