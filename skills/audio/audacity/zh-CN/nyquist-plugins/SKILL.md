---
name: audacity-nyquist-plugins
title: "插件管理器与 Nyquist 提示符"
description: "重新扫描效果模块，启用 Nyquist 扩展，或对选区运行一次性处理。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["插件管理器", "Nyquist 提示符", "Nyquist 插件安装程序"]
sources:
  - title: "Audacity Manual · Plugin Manager - Add / Remove Effects, Generators and Analyzers"
    url: "https://manual.audacityteam.org/man/manage_effects_generators_and_analyzers.html"
  - title: "Audacity Manual · Nyquist Plugin Installer"
    url: "https://manual.audacityteam.org/man/nyquist_plug_in_installer.html"
  - title: "Audacity Manual · Nyquist Prompt"
    url: "https://manual.audacityteam.org/man/nyquist_prompt.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 插件管理器与 Nyquist 提示符

管理器控制已安装插件是否出现在菜单中。提示符可对所选音频直接执行命令。

1. 打开 `效果器 > 插件管理器`。将插件放入受支持目录后点 `重新扫描`。将 `显示` 筛为 `未启用` 查找未启用项。

2. 勾选 `已启用` 列并确认。取消勾选只隐藏命令，已安装文件仍保留。

3. 对于下载的 .ny 文件，用 `工具 > Nyquist 插件安装程序` 复制到用户插件目录。重启后查看对应的效果、分析或工具菜单。

![选区 100%，Nyquist 提示符 × 0.5，结果 −6.02 dB](./assets/diagram.svg)

4. 单次操作可选音频，打开 `工具 > Nyquist 提示符`。输入 `(mult 0.5 *track*)` 将振幅减半，约降低 6.02 dB。

5. `应用` 把返回的音频写入选区。`调试` 执行命令并输出诊断信息。若返回文本则显示消息，采样不变。
