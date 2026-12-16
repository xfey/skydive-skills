---
name: civ6-housing
title: "剩余食物与住房门槛"
description: "计算有效增长，分辨住房限制和饥荒。"
app: civilization-6
app_name: "文明 VI"
app_version: "风云变幻"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["住房", "食物", "发展", "粮仓"]
sources:
  - title: "文明百科 · 发展"
    url: "https://www.civilopedia.net/zh-CN/gathering-storm/concepts/cities_12/"
  - title: "文明百科 · 住房"
    url: "https://www.civilopedia.net/zh-CN/gathering-storm/concepts/cities_14/"
---

# 剩余食物与住房门槛

打开**城市旗帜 → 城市详情 → 发展**，同时看人口、住房和剩余食物。每位公民通常每回合消耗 **2食物**。

- 先扣消耗再算发展倍率。6人口产16食物，剩余为4。收支平衡时停止增长，赤字会消耗储粮。

- 住房减人口得空余量。空余至少2时正常发展，只剩1时减半，达到上限后只剩四分之一。

![剩余4食物时的增长 · 空余至少2 → 4 · 空余1 → 2 · 达到上限 → 1 · 超出5 → 0](./assets/housing.svg)

- 6人口、6住房时，若无其他修正，剩余4食物仅贡献1点增长。人口超出住房5点后，即使有余粮也停止增长。

- **粮仓**提供+2住房和+1食物。农场、牧场、种植园、营地通常每两座合计提供1住房。建成后查看城市住房明细。

- 缺水城市可比较水渠与社区。水渠把水源相关的基础住房补到6，惊艳魅力的社区则独立增加6住房。
