---
name: civ6-settling
title: "建城间距、水源与市中心产出"
description: "计算市中心间距，判断建城后能保留哪些产出。"
app: civilization-6
app_name: "文明 VI"
app_version: "风云变幻"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["开拓者", "住房", "淡水", "市中心"]
sources:
  - title: "文明百科 · 在哪里建造城市"
    url: "https://www.civilopedia.net/zh-CN/gathering-storm/concepts/cities_3/"
  - title: "文明百科 · 水"
    url: "https://www.civilopedia.net/zh-CN/gathering-storm/concepts/cities_15/"
---

# 建城间距、水源与市中心产出

选中**开拓者 → 建立城市**可在所在格建城。落城前按 **4** 打开开拓者滤镜，用 **G** 看边线、**Y** 看产出。

- 同一陆块两座市中心之间至少**隔三格**，即距离至少4。不同陆块有时可相距3格。隔着狭窄水道也要看红色禁建范围。

- 沿河、临湖或靠绿洲时，在基础2住房上加3。仅临海加1。河口取较高值，首都宫殿另加1。

![建筑加成前的住房 · 中间隔三格，距离为4 · 淡水  +3  →  5住房 · 仅海岸  +1  →  3住房 · 缺水  +0  →  2住房](./assets/settling.svg)

- 建城通常直接移除树林、雨林和沼泽，没有收获收益。先计算下层单元格，再分别把食物补至至少 **2**、生产力补至至少 **1**。

- 裸露的平原丘陵保留2生产力并补到2食物。若无其他修正，平坦草原上的树林消失后剩2食物、1生产力。

- 市中心下的奢侈品资源自动接通，战略资源揭示后开始供应全国。计算资源自身产出时不要计入假设建造的改良设施加成。
