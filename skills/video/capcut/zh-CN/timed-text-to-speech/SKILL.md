---
name: capcut-timed-text-to-speech
title: "文本朗读与分句时长控制"
description: "分句生成配音，分开处理发音稿和显示稿，只修正超时的一句。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [文本朗读, 配音, 多音字, 断句, 声画同步]
sources:
  - title: "How To Do Text To Speech In CapCut PC - Full Guide · GuideRealm"
    url: "https://www.youtube.com/watch?v=KkwKeus5bv4"
  - title: "剪映如何配音(电脑和手机) | 文本转语音 | 文本朗读 · Allen Low"
    url: "https://www.youtube.com/watch?v=BNsttBPMh0c"
  - title: "Text to Speech Online Free | 200+ AI Voices | CapCut TTS"
    url: "https://www.capcut.com/tools/text-to-speech"
---

# 文本朗读与分句时长控制

每句单独建文本片段，即可独立生成和替换配音。原配音时长除以可用时长，就是填满区间所需的倍速。

1. 在目标起点按 **M** 打标记。用 `文本 > 新建文本` 按标记分句。用同音字纠正发音时，另留正式显示字幕。

2. 选文本片段，点 **文本朗读**，试听音色后点 **开始朗读**。将配音的波形起点对齐标记，相关片段沿用同一音色。

![只调整第一段配音的速度](./assets/tracks.svg)

3. 超时较多或读音不准时，缩短文稿或调整读法，只重新生成该段。将旧配音静音或移除。

4. 若只超到 **3.15 秒**，选音频将 **变速** 设为 **1.05 倍**，有 **声音变调** 选项时取消勾选。隐藏朗读稿轨，保留正确显示的字幕。
