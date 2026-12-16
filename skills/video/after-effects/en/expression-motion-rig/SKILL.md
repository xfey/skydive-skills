---
name: after-effects-expression-motion-rig
title: "Motion expressions with wiggle(), loopOut() and velocityAtTime()"
description: "Control random amplitude, repeat keyed motion and derive damped overshoot from incoming velocity."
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

# Motion expressions with wiggle(), loopOut() and velocityAtTime()

**Option-click** a property stopwatch (Windows **Alt-click**) to enter an expression. In the JavaScript engine, `value` returns the property’s value before the expression is applied.

1. Create `Layer > New > Null Object` and name it `CTRL`. Apply `Effect > Expression Controls > Slider Control`. Select the effect, press **Return** (Windows **Enter**) and rename it `Shake`.
2. On **Position (P)** enter `wiggle(3,thisComp.layer("CTRL").effect("Shake")(1))`. The first argument sets changes per second. The indexed slider supplies amplitude in pixels across UI languages. Try **0–20 px**.
3. With at least two keys on **Rotation (R)**, use `loopOut("pingpong")` to alternate direction after the last key. Use `loopOut("cycle")` to restart from the first key. Match endpoint values to avoid a jump in a cycle.

![One slider drives shake while rotation repeats on its own](./assets/controls.svg)

4. For damped overshoot on **Scale (S)**, use two or more keys and keep the last incoming segment linear. Sample velocity just before the last key to set the rebound direction and amplitude.

```js
const k = key(numKeys).time;
const t = time - k;
const v = velocityAtTime(k - 0.001);
t < 0 ? value : value + v * 0.04 * Math.sin(18*t) * Math.exp(-6*t);
```

5. **0.04** scales the velocity contribution, **18** sets angular frequency in radians per second and **6** sets the decay rate. Easing the incoming speed to zero reduces the rebound.

![Scale crosses its final value with successively smaller oscillations](./assets/spring.svg)
