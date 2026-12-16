---
name: capture-one-ai-masking
title: "AI Subject, Background, People and AI Select"
description: "Automatic masks create a local layer. AI Select adds an object to a chosen mask by click or rectangle."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["AI Masking", "Subject", "Background", "People", "AI Select"]
sources:
  - title: "AI Masking"
    url: "https://support.captureone.com/hc/en-us/articles/14055231933853-AI-Masking"
  - title: "Combine Masks"
    url: "https://support.captureone.com/hc/en-us/articles/31021514753053-Combine-Masks"
---

# AI Subject, Background, People and AI Select

Automatic masks create a local layer. AI Select adds an object to a chosen mask by click or rectangle.

1. In **Adjust > Layers & Masks** click **Subject** or **Background** (16.3+). The Background mask selects the scene behind the subject. The **Image Layer** remains global.

2. Open **People** (16.5+) and select face skin, body skin, hair, brows or lips. Pupil and Iris and Sclera arrived in 16.5.2. Enable **Separate Masks** (16.5.5+) for one layer per chosen part.

![Subject (New layer) · Background (Surroundings) · People (Separate parts)](./assets/controls.svg)

3. With **AI Select**, hover for the preview, click to add or drag a rectangle around the intended object. Hold **⌥** (Windows **Alt**) for **AI Eraser**.

4. For a batch, enable **Edit All Selected** and click Subject or Background. Copying the resulting AI layer to other frames recalculates the selection for each image.
