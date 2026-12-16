---
name: logic-pro-smart-tempo
title: "Smart Tempo project modes and region following"
description: "Select Keep, Adapt or Auto and decide how closely individual recordings follow the project grid."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Smart Tempo", "Keep", "Adapt", "Auto", "Flex & Follow"]
sources:
  - title: "Apple · Logic Pro · Choose the Project Tempo mode"
    url: "https://support.apple.com/guide/logicpro/choose-the-project-tempo-mode-lgcpca199cf6/mac"
  - title: "Apple · Logic Pro · Choose the Smart Tempo setting"
    url: "https://support.apple.com/guide/logicpro/choose-the-smart-tempo-setting-lgcpb7abb9cc/mac"
  - title: "Apple · Logic Pro · What’s new in Logic Pro 12"
    url: "https://support.apple.com/guide/logicpro/whats-new-in-logic-pro-12-lgcp022a8b80/mac"
---

# Smart Tempo project modes and region following

The LCD decides whether the project grid can move. The Region inspector decides whether audio stretches with that grid.

1. Click the middle of the LCD tempo field. `Keep Project Tempo` preserves the existing tempo events during recording and import.

2. `Adapt Project Tempo` builds tempo changes from the incoming performance. Display the Tempo global track with **G** to see the result.

3. `Automatic Mode` keeps tempo where a musical reference exists. On the first recording in an empty project, metronome on means Keep and off means Adapt.

![Which timing map moves?](./assets/diagram.svg)

4. Select audio and press **I**. In 12.3 and later enable `Flex` and set `Smart Tempo` in the Region inspector. Earlier versions use `Flex & Follow`. Off ignores file tempo. On uses it for stretching.

5. Use `On + Align Bars` for downbeats, or `On + Align Bars and Beats` for tighter internal alignment. A wrong file downbeat needs correction before either can align properly.
