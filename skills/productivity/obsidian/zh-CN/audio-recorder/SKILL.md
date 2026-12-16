---
name: obsidian-audio-recorder
title: "录音机文件与播放嵌入"
description: "控制录音起止、指定附件位置，在其他笔记复用音频。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["录音机", "开始/结束录音", "附件默认存放路径"]
sources:
  - title: "Obsidian 帮助 · 录音机"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E5%BD%95%E9%9F%B3%E6%9C%BA.md"
  - title: "Obsidian 帮助 · 附件"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E9%99%84%E4%BB%B6.md"
  - title: "Obsidian 帮助 · 插入文件"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E9%93%BE%E6%8E%A5%E7%AC%94%E8%AE%B0%E4%B8%8E%E6%96%87%E4%BB%B6/%E6%8F%92%E5%85%A5%E6%96%87%E4%BB%B6.md"
---

# 录音机文件与播放嵌入

**录音机**在结束录音时生成音频附件，并在当前笔记末尾插入播放器。

1. 启用`设置 > 核心插件 > 录音机`。录音前在`设置 > 文件与链接 > 附件默认存放路径`选择音频文件的保存位置。

2. 打开接收录音的笔记。按 `⌘P`（`Ctrl+P`）执行**开始录音**。若系统弹出提示，允许麦克风访问。

![从麦克风输入到可复用的文件](./assets/audio-recorder.svg)

3. 执行**结束录音**前切回目标笔记。播放器会插入末尾，移动对应 Markdown 行即可调整位置。

4. 在其他笔记输入 `![[`，选择带实际扩展名的录音文件。去掉 `!` 即显示普通链接。可在`设置 > 快捷键`给录音命令绑定按键。
