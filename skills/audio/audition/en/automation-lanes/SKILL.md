---
name: audition-automation-lanes
title: "Clip envelopes and track automation lanes"
description: "Choose whether keyframes move with a clip or remain anchored to the session timeline."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Clip Envelopes", "Automation Lanes", "Keyframes"]
sources:
  - title: "Automate mixes with envelopes in Adobe Audition CC | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/automating-mixes-envelopes1.html"
  - title: "Applying effects while working on multitrack sessions | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
---

# Clip envelopes and track automation lanes

A clip envelope follows its media. Track automation stays at session time and affects whatever plays through that track.

1. In Multitrack enable `Multitrack > Enable Clip Keyframe Editing`. Use the yellow clip line for volume. On stereo tracks the blue pan line runs from full left at the top to full right below.

2. In the clip’s upper-right parameter menu show a clip effect control or **Rack Power**. An asterisk identifies a parameter with edited keyframes.

![Linear · Between points · Hold · Step at next point · Spline Curves · Smooth transition](./assets/diagram.svg)

3. Click the envelope to add points. Keep two outside points at the original level and move two inner points to shape a local dip.

4. For track automation expand the triangle beside **Read**. Choose **Show Envelopes** and a track volume, pan or effect parameter. Each parameter has its own line.

5. Use **Hold** for switches, linear transitions for constant rates or right-click the envelope and choose **Spline Curves** for smooth moves. **Edit Keyframe** accepts exact values.
