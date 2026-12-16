---
name: raycast-unit-currency
title: "换算单位、汇率和百分比"
description: "直接在主搜索输入自然语言算式，按需取得带格式的结果或纯数值。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Calculator", "Currency", "Units", "Percentages", "搜索计算"]
sources:
  - title: "Calculator · Raycast Manual"
    url: "https://manual.raycast.com/calculator"
  - title: "Search Bar · Raycast Manual"
    url: "https://manual.raycast.com/search-bar"
---

# 换算单位、汇率和百分比

直接在主搜索输入自然语言算式，按需取得带格式的结果或纯数值。

1. 在 **Root Search** 输入 `10ft in m`。**Calculator** 会在左侧显示算式，右侧实时显示换算结果。

2. 用 `2 inches in px at 72 ppi` 指定换算密度。同样的长度，密度翻倍时像素数也会翻倍。

3. 输入 `100 USD in GBP`。若汇率似乎没有更新，选中结果后用 `⌘K → Refresh Currencies` 刷新。

![10ft in m → 3.048 米 · 2 inches in px at 72 ppi → 144 像素 · 20% of 500 → 纯数值 100](./assets/diagram.svg)

4. `20% of 500` 求出占比对应的金额 100。`20% discount off $500` 求的是打折后应付的 400 美元。

5. 按 `↩` 复制显示结果，`⌘↩` 直接粘贴到当前 App，`⌥⌘C` 复制不带格式的数值。

6. 选 **Put Answer in Search Bar** 可把结果放回搜索框继续计算。`⌥⇧⌘C` 同时复制算式和结果。
