---
name: audition-analysis-panels
title: "频率分析与振幅统计数据"
description: "对照平均频谱，检查采样峰值并读取 RMS 电平分布。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["频率分析", "振幅统计数据", "RMS"]
sources:
  - title: "使用 Audition 分析相位、频率和振幅 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/analyzing-phase-frequency-amplitude.html"
  - title: "在 Adobe Audition 中选择音频和音频范围 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/editing-audio-files/selecting-audio.html"
---

# 频率分析与振幅统计数据

频谱按频率显示能量分布，RMS 直方图显示各电平出现的频度。

1. 在波形中选择区间。打开`窗口 > 频率分析`，点**扫描选区**获取全段平均值。光标读数只描述一个时刻。

2. 增大 **FFT 大小**可分辨相邻谱峰。悬停在图线上读取频率和振幅，切换对数刻度展开低频端。

![频率分析 · 频率 →   振幅 ↑ · 定格 · 叠加两次扫描 · RMS 直方图 · 分贝 →   出现频度 ↑](./assets/diagram.svg)

3. 点**定格**，选择另一区间并用相同 FFT 和刻度扫描。再点同一定格按钮释放曲线。

4. 打开`窗口 > 振幅统计数据`，点**扫描选择项**。在**常规**中比较各声道峰值、可能削波的采样和 DC 偏移。

5. 切到 **RMS 直方图**并选择声道。密集区反映常见电平，可用于确定压缩阈值。改变选区后重新扫描。
