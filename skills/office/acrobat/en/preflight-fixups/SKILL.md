---
name: acrobat-preflight-fixups
title: "Single fixups for fonts, page scale and annotations"
description: "Scope a one-off Preflight change and distinguish font embedding, outlining, scaling and flattening."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Preflight", "Single Fixups", "Embed fonts", "Scale pages"]
sources:
  - title: "Correcting problem areas with the Preflight tool (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/correcting-problem-areas-preflight-tool.html"
  - title: "Preflight libraries (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/preflight-libraries-acrobat-pro.html"
  - title: "Viewing preflight results, objects, and resources (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/viewing-preflight-results-objects-resources.html"
---

# Single fixups for fonts, page scale and annotations

Scope a one-off Preflight change and distinguish font embedding, outlining, scaling and flattening.

1. Choose `All tools > Use print production > Preflight` and the wrench **Select Single Fixups**. Search by operation across libraries. Use **Options > Duplicate Fixup** for a changed target size or condition, leaving the supplied fixup intact.

2. Search `embed fonts` to retain live text. Missing font files or licensing restrictions can prevent embedding. A font-to-outlines fixup converts glyphs to paths, sacrificing ordinary text search, tagging semantics and editing.

![Embed fonts → Text retained · Outlines → Glyphs → paths · Flatten → Markup → page](./assets/preflight-fixups.svg)

3. For `scale pages` inspect the target dimensions, aspect handling and page boxes. Scaling content changes measured distances. Cropping only changes the visible boundary. Check trim and bleed after resizing.

4. For `flatten annotations` check whether form fields are also covered. Run **Fix** on a copy and inspect **Results**. A fixup permanently changes matching objects and is separate from a single check that only reports matches.
