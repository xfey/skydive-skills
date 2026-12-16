---
name: powertoys-paste-custom
title: "Configure Advanced Paste providers and custom actions"
description: "Choose a default model, override it per format and preview generated output."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Advanced Paste", "Paste with AI", "Custom format preview"]
sources:
  - title: "Advanced Paste · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/advanced-paste"
---

# Configure Advanced Paste providers and custom actions

Choose a default model, override it per format and preview generated output.

1. Open **PowerToys Settings > Advanced Paste > Paste with AI**. Enable the feature and choose **Model providers > Add model**.

2. Choose an online provider with its required endpoint or key, or a configured local provider such as Ollama. **Save** and set the default. Online transforms send content to that provider.

3. Under **Custom actions** enter a name, description and format prompt. Leave the model unset to inherit the default or choose an override for this action.

![Provider — Local or online → Saved format — Action + hotkey → Preview — Before paste](./assets/diagram.svg)

4. Choose whether to show the action in **Win+Shift+V** and assign an optional shortcut. Hide the AI input box to keep saved actions without the free-form field.

5. Enable **Custom format preview** to inspect transformed text before insertion. **Fix spelling and grammar > Coaching mode** can show explanations for individual corrections.
