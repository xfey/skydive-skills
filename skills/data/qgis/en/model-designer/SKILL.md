---
name: qgis-model-designer
title: "Model Designer inputs, dependencies and outputs"
description: "Connect Processing algorithms into a reusable graph with exposed parameters and named outputs."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Model Designer", "Model Input", "Dependencies", "Model Output", "model3"]
sources:
  - title: "QGIS 3.44 · Model Designer"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing/modeler.html"
---

# Model Designer inputs, dependencies and outputs

A model input becomes a control in the run dialog. Links between algorithms carry values and determine execution order.

1. Open **Processing → Model Designer** with **⌘⌥G** (**Ctrl+Alt+G**). Name the model and group. Add a vector input and a distance parameter tied to its units.

2. Add **Buffer** and switch its layer and distance sources from fixed values to the corresponding model inputs. Feed the resulting layer to **Dissolve** using the previous algorithm’s output.

![A reusable Processing graph](./assets/controls.svg)

3. Mark the dissolved result as **Model Output** and name it. Leave intermediate buffers internal unless callers also need that layer. Use **Dependencies** for required ordering without a data connection.

4. Choose **Reorder Model Inputs** to group related controls in the run dialog. This changes the form order independently of the execution dependencies.

5. Save to the profile’s models folder as `.model3` for toolbox reuse or store the model in the project. Reopen the model from the toolbox to run it with different inputs.
