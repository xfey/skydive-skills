---
name: minecraft-repeater
title: "红石中继器延迟与侧向锁定"
description: "设置单向延迟、恢复信号强度并锁存当前输出。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["红石中继器", "红石电路", "红石", "锁定"]
sources:
  - title: "Minecraft Wiki · 红石中继器"
    url: "https://zh.minecraft.wiki/w/%E7%BA%A2%E7%9F%B3%E4%B8%AD%E7%BB%A7%E5%99%A8"
  - title: "Minecraft Wiki · 红石电路"
    url: "https://zh.minecraft.wiki/w/%E7%BA%A2%E7%9F%B3%E7%94%B5%E8%B7%AF"
---

# 红石中继器延迟与侧向锁定

放置**红石中继器**，箭头指向目标，后端接输入。固定的前端火把标出输出端。

- 后端收到任意正强度信号都会在前端输出 15。中继器阻止信号倒流，也可隔开相邻的平行线路。

- 右击中继器可循环设置 1、2、3、4 红石刻。一红石刻等于两游戏刻，正常为 0.1 秒。

![1 红石刻 · 0.1 秒 · 2 红石刻 · 0.2 秒 · 3 红石刻 · 0.3 秒 · 4 红石刻 · 0.4 秒](./assets/repeater.svg)

- 串联时延迟相加。4 刻和 2 刻串联得到 6 红石刻延迟。短的开启脉冲可被延长到中继器的设置时长。

- 让激活的中继器或比较器正对其侧面。横杆表示输出已锁定，亮灭均可保持。单独的侧向红石线不能锁定。

- 撤去侧面信号后重新跟随后端输入。设计锁存时让锁定时刻与输入跳变错开。
