---
name: minecraft-furnace
title: "熔炉槽位与燃料用量"
description: "按燃烧时长计算批次，分配自动输入和输出方向。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["熔炉", "烧炼", "漏斗", "燃料"]
sources:
  - title: "Minecraft Wiki · 熔炉"
    url: "https://zh.minecraft.wiki/w/%E7%86%94%E7%82%89"
  - title: "Minecraft Wiki · 烧炼"
    url: "https://zh.minecraft.wiki/w/%E7%83%A7%E7%82%BC"
  - title: "Minecraft Wiki · 漏斗"
    url: "https://zh.minecraft.wiki/w/%E6%BC%8F%E6%96%97"
---

# 熔炉槽位与燃料用量

打开熔炉。原料放火焰上方，燃料放下方。**火焰**显示剩余燃烧时间，**箭头**显示当前物品的烧炼进度。

- 普通配方通常需要 200 游戏刻，即 10 秒。一个煤炭或木炭燃烧 1,600 游戏刻，连续烧炼可完成 8 次。

- 烧炼 17 件普通原料要准备 3 个煤炭。产物格堵塞或原料用尽时，已经点燃的燃料仍会消耗。

![上方进料，侧面供燃料，下方提取产物](./assets/furnace.svg)

- 产物不同或已有物品堆已满会阻止下一次烧炼。取走产物，或确保下个配方的产物能与之堆叠。

- 上方漏斗朝下送原料，侧面漏斗朝内送燃料。正下方的漏斗抽取产物，也可取走空桶。

- Java 版中漏斗取走产物时，配方经验留在熔炉里。随后手动取出一次产物即可领取累计经验。
