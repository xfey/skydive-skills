---
name: after-effects-expression-motion-rig
title: "Rig a looping badge with adjustable shake and spring-back"
description: "Combine loopOut, a shared Slider Control and velocity-driven overshoot on separate transform properties."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: [expressions, Slider Control, wiggle, loopOut, inertial bounce, velocityAtTime]
sources:
  - title: "Using expression controls"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-expressions/expression-controls/expression-controls.html"
  - title: "Expression language in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-expressions/expression-language-reference/expression-language-reference.html"
  - title: "School of Motion • How to Use the Loop Expression in After Effects"
    url: "https://schoolofmotion.com/blog/loop-expression-after-effects"
  - title: "School of Motion • How to Use the Wiggle Expression in After Effects"
    url: "https://schoolofmotion.com/blog/wiggle-expression"
---

# Rig a looping badge with adjustable shake and spring-back

Use the JavaScript expression engine and a 2D badge with an unseparated Position property. **Option-click** a property stopwatch (Windows **Alt-click**) to enter each expression.

1. Choose `Layer > New > Null Object` and name it `CTRL`. Apply `Effect > Expression Controls > Slider Control`. Select the effect, press **Return** (Windows **Enter**) and rename it `Shake`. Set **Slider** to **12**.
2. On the badge’s **Position (P)** use `wiggle(3,thisComp.layer("CTRL").effect("Shake")(1))`. This samples the first control by index, so the same code works across UI languages. Animate Shake down to **0** to stop the jitter.
3. Key **Rotation (R)** at **−8°** and **+8°** half a second apart. Apply **F9**, then enter `loopOut("pingpong")` on Rotation. It retraces the keys after the last one.

![One slider drives shake while rotation repeats on its own](./assets/controls.svg)

4. Key **Scale (S)** from **70% to 100%** over **6 frames**. Keep the last incoming segment linear. Paste this on Scale for a damped overshoot after the last key.

```js
const k = key(numKeys).time;
const t = time - k;
const v = velocityAtTime(k - 0.001);
t < 0 ? value : value + v * 0.04 * Math.sin(18*t) * Math.exp(-6*t);
```

5. Raise **0.04** for more travel or **6** for faster decay. A fully eased stop has almost no incoming velocity, so it produces little rebound.

![Scale crosses its final value with successively smaller oscillations](./assets/spring.svg)
