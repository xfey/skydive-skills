---
name: davinci-resolve-fairlight-mix-automation
title: "Fairlight 自动化的写入、修剪、吸附与锁存"
description: "选择绝对或相对录制，设置松开推子和停止播放时的自动化行为。"
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["Fairlight", "自动化", "吸附", "锁存", "推子"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3905–3913"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3905"
---

# Fairlight 自动化的写入、修剪、吸附与锁存

混音自动化按时间线位置记录调音台动作。写入或修剪决定记录的数值，触动和停止设置决定结束方式。

1. 按 **Shift+7** 到 Fairlight 页，点走带控制旁的 `自动化控制`。只录音量时在 `启用` 区选择 `推子`。声像、静音、均衡器可分别启用。

2. 写入（Write）用绝对位置覆盖原值。修剪（Trim）在原曲线上叠加偏移，保留起伏。相对调整从推子单位增益开始。

3. 在 `触动` 中选 `吸附`，松开后渐变回原曲线。`锁存` 松开后持续写入最后的值直到停止。混合模式下推子吸附，其他控件锁存。

![松手后吸附返回原值，锁存保持至停止](./assets/diagram.svg)

4. 在 `在停止时` 选返回（Return）渐变回原数据。事件延至下个已录事件。保持会覆盖此后直到轨道末尾的自动化。

5. 按 **空格** 播放，移动推子后停止。关闭触动并取消单独通道的自动化录制待命，即可回放而不写入新数据。
