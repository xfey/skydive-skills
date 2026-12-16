---
name: premiere-pro-enhance-speech
title: "Enhance Speech: Mix Amount, Source Separation and Model Choice"
description: "Blend enhanced dialogue with the original or adjust separated audio layers in builds with Enhance Audio."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Enhance Speech", "Enhance Audio", "Essential Sound", "dialogue"]
sources:
  - title: "Enhance speech in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/enhance-speech.html"
  - title: "Apply Enhance Audio to clips in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/apply-enhance-audio-to-clips.html"
---

# Enhance Speech: Mix Amount, Source Separation and Model Choice

Premiere exposes speech enhancement through two interfaces depending on version. Use the controls shown for the selected clip.

1. In the **Essential Sound** workflow, select timeline audio, choose **Window > Essential Sound > Dialogue > Enhance Speech** and click **Enhance**. Analysis runs in the background.

2. Drag **Mix Amount** toward the original to retain room sound or toward enhanced speech for stronger isolation. Reduce the blend if consonants lose definition.

3. In builds with **Enhance Audio**, choose **Window > Properties > Audio > Enhance Audio**. Analysis separates dialogue, music, ambience and effects. **Dialogue Volume** changes level independently of **Enhancement**.

![Speech enhancement and layer controls](./assets/controls.svg)

4. Set **Enhancement** to 0% for original dialogue tone. Use **Reverb** for room reflections. In settings, **Enhance Speech V1** runs locally and **V2** uses Firefly cloud processing and generative credits.

5. Choose **Split into Clips** for separate tracks. In the layered workflow, extending beyond the five-second analysis handles processes only the additional material.
