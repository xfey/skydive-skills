---
name: raycast-quicklink-targets
title: "Open a Quicklink in a specific app"
description: "Save a web page, local folder or app URL and override its default handler on Mac."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Create Quicklink", "Open With", "Prefer Existing Tabs"]
sources:
  - title: "Quicklinks · Raycast Manual"
    url: "https://manual.raycast.com/quicklinks"
  - title: "New in Raycast v2 · Raycast Manual"
    url: "https://manual.raycast.com/new-in-v2"
---

# Open a Quicklink in a specific app

Save a web page, local folder or app URL and override its default handler on Mac.

1. Run **Create Quicklink** and fill **Link** with a URL, a path such as `~/Documents` or a supported app deeplink.

2. With Finder active, select a file before starting the command to prefill its path. Browser autofill may request macOS **Automation** access.

3. Set **Name** and **Icon**. Choose **Open With** to send a folder to an editor or a site to a particular browser.

![Link → URL or local path · Open With → Choose the target app · Prefer Existing Tabs → Reuse an open page](./assets/diagram.svg)

4. Add **Tags** and press `⌘↩` for **Save Quicklink**. Search the saved name in Root Search and press `↩` to open it.

5. In **Search Quicklinks**, press `⌘P` to filter by tag. On a result use `⌘K → Open With` to choose a different target for this launch.

6. Enable **Settings → Quicklinks → Prefer Existing Tabs** to focus a matching URL already open in a supported browser.
