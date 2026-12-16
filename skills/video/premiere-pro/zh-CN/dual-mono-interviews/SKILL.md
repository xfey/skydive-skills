---
name: premiere-pro-dual-mono-interviews
title: "音频声道：立体声、双单声道与源声道映射"
description: "剪辑前将源声道映射到独立单声道剪辑或一对立体声声道。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["音频声道", "双单声道", "声道映射", "立体声"]
sources:
  - title: "在 Premiere 中更改源音频声道映射 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/advanced-audio-techniques/change-source-audio-channel-mapping.html"
  - title: "在 Premiere 中导入时映射源音频声道 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-audio-effects/advanced-audio-techniques/map-source-audio-channels-on-import.html"
  - title: "Premiere 键盘快捷键 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# 音频声道：立体声、双单声道与源声道映射

**剪辑声道格式**决定源录音以何种声道组合进入时间轴。附加代理前在原始媒体上设置。

1. 在**项目**中选接线相同的录音，按 **Shift+G** 打开**剪辑 > 修改 > 音频声道**。用**回放**逐列试听源声道。

2. 要保留左右声像，选**立体声**并设一个剪辑。要独立处理，选**剪辑声道格式 > 单声道**，将**音频剪辑数量**设为 **2**。

![每个输入只分配一次](./assets/mapping.svg)

3. 在矩阵中让剪辑 1 只勾 L，剪辑 2 只勾 R。若仅一路有用，设一个单声道剪辑，仅勾对应列。点**确定**。

4. 重新打开已修改的源素材，把两路音频分别修补到 A1、A2，再插入一小段。已有时间轴实例可能仍沿用旧映射。

5. 按 **Shift+6** 打开**音轨混合器**，逐轨独奏辨认输入。用两条单声道轨的声像控件独立定位，分别用推子控制电平。

![映射后分别调整电平](./assets/levels.svg)
