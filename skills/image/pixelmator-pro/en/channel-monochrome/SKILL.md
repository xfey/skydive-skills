---
name: pixelmator-pro-channel-monochrome
title: "Channel Mixer, Black & White and Color Monochrome"
description: "Remix RGB inputs, control grayscale separation or tint the tonal scale with one color."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Channel Mixer", "Black & White", "Color Monochrome"]
sources:
  - title: "Mix color channels in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-nz/guide/pixelmator-pro/pix5315004bc/mac"
  - title: "Convert an image to monochrome in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pix96b22cf98/mac"
---

# Channel Mixer, Black & White and Color Monochrome

1. Open `Color Adjustments (A) > Channel Mixer`. Select the Red, Green or Blue tab for the **output** channel. Its three sliders weight the source channels.

2. For example, on Red set red to 80%, green to 20%, blue and Constant to zero. Only the red output becomes 0.8R + 0.2G. Neutral grays remain neutral.

3. **Constant** offsets the entire channel. Increase Blue to bias toward blue or reduce it for yellow. Check dark neutrals because the offset affects black too.

![RGB input / Weighted gray / Single tint](./assets/diagram.svg)

4. Enable **Black & White** to combine RGB into a single brightness result. Keep the three weights at or below 100% in total as a starting point to protect highlights.

5. Raise **Tone** to brighten originally saturated regions. Reduce **Intensity** for partial desaturation.

6. For a tinted scale use **Color Monochrome**, pick a color from the well or canvas and adjust Intensity. This gives a single hue across different original colors.
