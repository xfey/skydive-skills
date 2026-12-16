---
name: balatro-joker-order
title: "小丑牌排序与倍率连乘"
description: "在同一计分阶段内，把加倍率的效果拖到乘倍率的效果前面。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["小丑牌", "加倍率", "乘倍率", "多彩"]
sources:
  - title: "Balatro Wiki · Activation sequence"
    url: "https://balatrowiki.org/w/Scoring"
  - title: "Balatro Wiki · Card modifiers"
    url: "https://balatrowiki.org/w/Card_modifiers"
---

# 小丑牌排序与倍率连乘

出牌前按住上排小丑牌，拖过相邻牌，在新位置松开。悬停看清是**加倍率**还是**乘倍率**。

- 独立计分效果按左加右乘排列。初始倍率 4，先 +10 再 ×3 得 42，反过来只有 22。

- 每个后续 ×2 都会把之前的加成翻倍。后面有 n 个翻倍效果，前置 +10 就贡献 10 × 2ⁿ 倍率。放最后仍只贡献 10。

![100 筹码 • 初始倍率 4 · +10 14 → ×3 42 → 得分 4,200 · ×3 12 → +10 22 → 得分 2,200](./assets/joker-order.svg)

- 单纯加筹码的牌可放在倍率效果任一侧。注意保留蓝图所需的相邻关系，它复制紧靠右边的小丑牌。

- 先看时机。照片在人物牌计分时就翻倍，无论独立加倍率的小丑牌放在哪都晚于它。可将同样在单牌计分时加倍率的效果移到照片前。

- 同一张小丑牌上，闪箔或镭射先于独立能力，多彩在其后。即便本身不加分，版本也会影响合适的位置。
