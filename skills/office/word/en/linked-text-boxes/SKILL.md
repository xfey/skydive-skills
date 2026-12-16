---
name: word-linked-text-boxes
title: "Linked text boxes and overflow direction"
description: "Route overflow through a chain of text boxes and break the chain without losing the source text."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Create Link", "Break Link", "Text Box", "Overflow"]
sources:
  - title: "Add, copy, or remove a text box in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/add-copy-or-remove-a-text-box-in-word"
  - title: "Select a shape or other object in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/select-a-shape-or-other-object-in-word"
---

# Linked text boxes and overflow direction

Linked **text boxes** contain one continuous text stream. Box size controls how much fits before the next box takes over.

1. Use `Insert > Text Box > Draw Text Box` twice. Put the text in the first box and keep the destination empty, including spaces. Use a fixed box height so overflow can occur.

2. Click the first border, then `Shape Format > Create Link`. When the pointer becomes a pitcher, click inside the empty destination. On Mac look in the **Text** group of **Shape Format**.

![Overflow follows the outgoing link](./assets/linked-text-boxes.svg)

3. Select the last box to extend the chain to another empty box. Shrinking an earlier box pushes words forward. Enlarging it pulls words back from later boxes.

4. Select the source border and choose **Break Link** or **Break Forward Link**. Text following the cut returns upstream and may be hidden until the box grows or a new link is made.
