---
title: Chart
type: docs
weight: 60
url: /python-java/examples/elements/chart/
keywords:
- chart
- add chart
- access chart
- remove chart
- update chart
- code examples
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Create, access, remove, and update charts in PowerPoint and OpenDocument presentations with Aspose.Slides for Python via Java."
---

This article demonstrates how to add, access, remove, and update charts in a presentation using **Aspose.Slides for Python via Java**.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

## **Add a Chart**

Add an area chart to the first slide and save the presentation.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import ChartType, License, Presentation, SaveFormat

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    # Add an area chart to the first slide.
    chart = slide.getShapes().addChart(ChartType.Area, 50, 50, 400, 300)

    observed = chart.getType() == ChartType.Area and chart.getChartData().getSeries().size() > 0
    presentation.save(str(output / "add_a_chart.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "add_a_chart.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Access a Chart**

Find the first chart in the shape collection on the first slide.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import Chart, ChartType, License, Presentation, SaveFormat

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    slide.getShapes().addChart(ChartType.Area, 50, 50, 400, 300)

    # Access the first chart on the slide.
    first_chart = None
    for index in range(slide.getShapes().size()):
        shape = slide.getShapes().get_Item(index)
        if isinstance(shape, Chart):
            first_chart = shape
            break

    if first_chart is None:
        print("The first slide contains no charts.")

    observed = first_chart.getChartData().getSeries().get_Item(0).getDataPoints().size() > 0
    presentation.save(str(output / "access_a_chart.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "access_a_chart.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove a Chart**

Remove the first chart from the slide and save the modified presentation.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import Chart, ChartType, License, Presentation, SaveFormat

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    slide.getShapes().addChart(ChartType.Area, 50, 50, 400, 300)

    # Find and remove the first chart on the slide.
    chart = None
    for index in range(slide.getShapes().size()):
        shape = slide.getShapes().get_Item(index)
        if isinstance(shape, Chart):
            chart = shape
            break

    if chart is not None:
        slide.getShapes().remove(chart)
    else:
        print("The first slide contains no charts.")

    observed = sum(isinstance(shape, Chart) for shape in slide.getShapes())
    presentation.save(str(output / "remove_a_chart.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_a_chart.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Update Chart Data**

Set a visible chart title and change the first data point to 125.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import Chart, ChartType, License, Presentation, SaveFormat

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    slide.getShapes().addChart(ChartType.Area, 50, 50, 400, 300)

    # Find the first chart on the slide.
    chart = None
    for index in range(slide.getShapes().size()):
        shape = slide.getShapes().get_Item(index)
        if isinstance(shape, Chart):
            chart = shape
            break

    if chart is not None:
        # Display the chart title and change its text.
        chart.setTitle(True)
        chart.getChartTitle().addTextFrameForOverriding("Sales Report")
        point = chart.getChartData().getSeries().get_Item(0).getDataPoints().get_Item(0)
        cell = point.getValue().getAsCell()
        cell.setValue(jpype.JDouble(125.0))
    else:
        print("The first slide contains no charts.")

    observed = float(cell.getValue())
    presentation.save(str(output / "update_chart_data.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "update_chart_data.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```
