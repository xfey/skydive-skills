---
name: audacity-delay
title: "延迟间距、逐次电平与音高变化"
description: "设置等距或渐变回声，计算逐次电平、音高与尾音长度。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["延迟", "延迟类型", "回响次数"]
sources:
  - title: "Audacity Manual · Delay"
    url: "https://manual.audacityteam.org/man/delay.html"
  - title: "Audacity Manual · Reverb"
    url: "https://manual.audacityteam.org/man/reverb.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 延迟间距、逐次电平与音高变化

延迟产生可辨的重复声。每一步都可以改变下一次回声的间距与音色。

1. 选音频，打开 `效果器 > 延迟与混响 > 延迟`。`延迟类型` 下的 `常规` 使用固定间距，弹跳模式逐次缩短或延长间距。

2. 四分音符的 `延迟时间（秒）` = 60 ÷ BPM。120 BPM 下，0.5 秒为四分音符，0.25 秒为八分音符。

3. `每次回声延迟水平（dB）` 设 −6，`回响次数` 设 3，三次回声相对原声分别为 −6、−12、−18 dB。

![常规 每次 0.5 秒，间距递减 逐次加快，间距递增 逐次放慢](./assets/diagram.svg)

4. `每次回响的音高变化（半音程）` 逐次累积。要升调并保持速度，在 `音高变化效果` 下选变调算法。

5. 开启 `允许持续时长变更` 可保留尾音。等距且不变调时，三次 0.5 秒延迟增加 1.5 秒。固定时长会截断晚到的回声。
