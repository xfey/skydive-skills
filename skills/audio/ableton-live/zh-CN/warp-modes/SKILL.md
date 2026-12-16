---
name: ableton-live-warp-modes
title: "Warp 算法与 Beats 瞬态循环"
description: "选择六种伸缩模式，控制粒子尾音、变速变调联动和共振峰保留量。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Beats", "Tones", "Texture", "Re-Pitch", "Complex Pro"]
sources:
  - title: "Ableton · Live 12 · 音频 Clips，速度，Warping"
    url: "https://www.ableton.com/zh-cn/live-manual/12/audio-clips-tempo-and-warping/#warp-modes"
---

# Warp 算法与 Beats 瞬态循环

在 Clip 视窗启用 `Warp`，按变速时需要保留的声音特征选择模式。

1. **Beats** 保留起音。将 `Preserve` 设为 `Transients` 或固定节拍单位。瞬态包络从 **100** 降到 **0** 时尾音逐渐缩短，产生门限效果。

2. 瞬态循环模式中，单次播放在粒子结束后留白，向前循环从中段过零点重播，往复循环先倒放至该点再正放。

3. **Tones** 根据单音素材的音高特征微调 `Grain Size`。**Texture** 使用固定粒子大小，适合弥散音色，用 `Flux` 增加随机性。

![Beats 两个瞬态之间的播放方式](./assets/diagram.svg)

4. **Re-Pitch** 联动速度和音高。速度加倍会升高一个八度，不能独立移调。

5. **Complex** 适合混合素材。**Complex Pro** 的 `Formants` 设为 **100%** 可在移调时保留共振峰。`Envelope` 从 **128** 起调，高音区可调低，低音区可调高。
