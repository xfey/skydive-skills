---
name: raycast-snippet-keywords
title: "Control snippet keywords and delimiters"
description: "Expand abbreviations in text fields and keep specific apps out of automatic expansion."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Expansion Mode", "Create Snippet", "Keyword", "Disabled Applications"]
sources:
  - title: "Snippets · Raycast Manual"
    url: "https://manual.raycast.com/snippets"
---

# Control snippet keywords and delimiters

Expand abbreviations in text fields and keep specific apps out of automatic expansion.

1. Run **Create Snippet**. Fill **Snippet Text** with the replacement, set **Name** for lookup and enter a distinct **Keyword** such as `;;sig`.

2. Save with `⌘↩`. Type the keyword in the destination app. Leave **Keyword** empty for manual use through **Search Snippets**.

3. In **Settings → Snippets**, turn on **Enable Snippet Expansion**. Choose **Expansion Mode → Immediately** to expand on the last character.

![Immediately → ;;sig becomes text · Keeping → Text plus the space · Discarding → Text without the space](./assets/diagram.svg)

4. **After Delimiter (keeping)** waits for a space or punctuation and retains it. **After Delimiter (discarding)** consumes the trigger character.

5. Add apps under **Disabled Applications → +** to suppress automatic replacements only there. Manual paste remains available.

6. For partial expansions, slow **Response Time** to **Delayed** or **Extended**. If no keywords fire, allow Raycast in macOS **Privacy & Security → Accessibility**.
