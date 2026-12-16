---
name: word-wrap-anchors
title: "Picture wrapping, edit points and object anchors"
description: "Shape a text contour around a floating picture and separate its page position from its paragraph anchor."
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: ["Wrap Text", "Edit Wrap Points", "Lock anchor", "Move with text"]
sources:
  - title: "Wrap text around a picture in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/training/wrap-text-around-a-picture-in-word"
  - title: "Wrap text and move pictures in Word | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/wrap-text-and-move-pictures-in-word"
---

# Picture wrapping, edit points and object anchors

**In Line with Text** treats a picture like a character. A floating picture is attached to a paragraph but has its own coordinates.

1. Use `Picture Format > Wrap Text`. **Square** reserves a rectangle. **Tight** follows the contour. **Through** can let text enter open parts of a custom contour.

2. Choose **Edit Wrap Points**. Drag a black point to change the path or pull on a red segment to add a point. Set **Distance from text** under **More Layout Options** for uniform clearance.

![Text flow around the same picture](./assets/wrap-anchors.svg)

3. Select the floating picture with ¶ visible. Enable **Object anchors** in `Word > Settings > View` (Windows `File > Options > Display`) if needed. Drag the unlocked anchor to another paragraph to change the association.

4. **Move with text** follows the paragraph. **Fix position on page** holds the page offset. **Lock anchor** in Position prevents reassignment when dragging the picture. It still shares a page with its anchor.
