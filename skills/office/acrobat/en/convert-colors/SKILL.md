---
name: acrobat-convert-colors
title: "Convert Colors, rendering intents and black preservation"
description: "Target RGB objects for CMYK conversion while controlling black type, gray and output intent."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Convert Colors", "CMYK", "Preserve Black", "Rendering Intent"]
sources:
  - title: "Color-managing documents"
    url: "https://helpx.adobe.com/acrobat/using/color-managing-documents.html"
  - title: "Output intents in PDFs (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/output-intents-pdfs-acrobat-pro.html"
  - title: "Correcting problem areas with the Preflight tool (Acrobat Pro)"
    url: "https://helpx.adobe.com/acrobat/using/correcting-problem-areas-preflight-tool.html"
---

# Convert Colors, rendering intents and black preservation

Target RGB objects for CMYK conversion while controlling black type, gray and output intent.

1. Open `All tools > Use print production > Convert colors`. Under **Matching Criteria** restrict object type and color type, for example images in RGB. Use separate rules for text or grayscale so existing press CMYK and spots stay outside the match.

2. Set **Conversion Command > Convert to Profile**, choose the CMYK profile and set **Rendering Intent**. **Relative Colorimetric** maps white and clips out-of-gamut colors. **Perceptual** can compress the gamut for photographs. Absolute colorimetric is useful for paper simulation.

![RGB image → Press ICC → CMYK · Pure black → K only · Gray 40% → 0 / 0 / 0 / 40](./assets/convert-colors.svg)

3. Enable **Preserve Black** for pure black text and line art. **Promote Gray to CMYK Black** sends matching gray to the K channel. A rule restricted to RGB will skip grayscale objects.

4. Choose pages, apply to a copy and isolate plates in **Output Preview**. A PDF/X output intent describes the intended printing condition. Assigning that description alone leaves object color numbers unchanged.
