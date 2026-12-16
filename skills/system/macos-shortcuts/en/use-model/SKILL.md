---
name: macos-shortcuts-use-model
title: "Use Model input, Follow Up and typed output"
description: "Feed an earlier result to Apple Intelligence and choose how its response enters the workflow."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Use Model", "Follow Up", "Output"]
sources:
  - title: "macOS Tahoe 26 makes the Mac more capable, productive, and intelligent than ever · Apple Newsroom"
    url: "https://www.apple.com/newsroom/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/"
  - title: "Use Apple Intelligence in Shortcuts · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-apple-intelligence-in-shortcuts-mchl91750563/mac"
  - title: "Use variables · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-variables-apdd02c2780c/7.0/mac/26"
---

# Use Model input, Follow Up and typed output

Feed an earlier result to Apple Intelligence and choose how its response enters the workflow.

1. On a supported Mac with Apple Intelligence enabled in macOS Tahoe, search for **Use Model**. Availability depends on device, language and region.

2. Click the model name. **On-Device** can work offline, **Cloud** uses Private Cloud Compute and **Extension Model** uses the configured extension where available.

3. Control-click the prompt field and choose `Insert Variable > Select Variable`. Pick the source text or image and describe the required output beside the token.

![Use Model — On-Device → Follow Up — Refine prompt → Output — Text or dictionary](./assets/diagram.svg)

4. Expand the card and enable **Follow Up** to refine the answer during a run. Leave it off to pass the first response directly to the next action.

5. Open **Output** to specify the response type. For a dictionary, name the expected keys in the prompt and check for missing values before a lookup drives a branch.
