---
name: premiere-pro-dual-mono-interviews
title: "把左右分录的采访拆成两条单声道"
description: "将左右声道分别映射到独立的单声道剪辑，让两个人声都居中并单独混音。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["双单声道", "音频声道", "声道映射", "领夹麦"]
sources:
  - title: "在 Premiere 中更改源音频声道映射 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/advanced-audio-techniques/change-source-audio-channel-mapping.html"
  - title: "在 Premiere 中导入时映射源音频声道 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/advanced-audio-techniques/map-source-audio-channels-on-import.html"
  - title: "Premiere 键盘快捷键 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 把左右分录的采访拆成两条单声道

录音机左声道录主持，右声道录嘉宾。剪辑前在未附加代理的原片上设置声道。

1. 在**项目**中选接线相同的录音，按 **Shift+G** 打开**剪辑 > 修改 > 音频声道**。用**回放**逐列试听源声道。
2. 将**剪辑声道格式**设为**单声道**，**音频剪辑数量**设为 **2**。清除矩阵内重复的勾选。

![每个输入只分配一次](./assets/mapping.svg)

3. 剪辑 1 只勾源 L，剪辑 2 只勾源 R，点**确定**。若只接了一只麦，右侧全是静音，就只建一个单声道剪辑并勾 L。
4. 重新打开已修改的源素材，把两路音频分别修补到 A1、A2，再插入一小段。已有时间轴实例可能仍沿用旧映射。
5. 按 **Shift+6** 打开**音轨混合器**，两轨声像都居中，逐轨独奏。对方发言时适当压低闲置话筒，减少串音。

![压低闲置麦克风](./assets/levels.svg)
