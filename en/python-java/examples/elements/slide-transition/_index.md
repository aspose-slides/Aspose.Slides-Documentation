---
title: Slide Transition
type: docs
weight: 110
url: /python-java/examples/elements/slide-transition/
keywords:
- code example
- slide transition
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Apply and remove slide transitions and set automatic slide advance timings with Aspose.Slides for Python via Java code examples for PPT, PPTX, and ODP presentations."
---

This article demonstrates applying slide transition effects and timings with **Aspose.Slides for Python via Java**.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

## **Add a Slide Transition**

Apply a fade transition effect to the first slide.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat, TransitionType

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

    # Apply a fade transition.
    slide.getSlideShowTransition().setType(TransitionType.Fade)

    observed = slide.getSlideShowTransition().getType() == TransitionType.Fade
    presentation.save(str(output / "add_a_slide_transition.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "add_a_slide_transition.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Access a Slide Transition**

Read the transition type currently assigned to a slide.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat, TransitionType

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

    slide.getSlideShowTransition().setType(TransitionType.Push)

    # Access the transition type.
    transition_type = slide.getSlideShowTransition().getType()

    observed = transition_type == TransitionType.Push
    presentation.save(str(output / "access_a_slide_transition.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "access_a_slide_transition.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove a Slide Transition**

Clear any transition effect. JPype exposes the Java constant named `None` as `None_` because `None` is a reserved word in Python.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat, TransitionType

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

    slide.getSlideShowTransition().setType(TransitionType.Fade)

    # Remove the transition effect.
    slide.getSlideShowTransition().setType(TransitionType.None_)

    observed = slide.getSlideShowTransition().getType() == TransitionType.None_
    presentation.save(str(output / "remove_a_slide_transition.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_a_slide_transition.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Set Transition Duration**

Specify how long the slide is displayed before advancing automatically. This example advances after two seconds and also allows advancing with a mouse click. This timing controls slide advance, not the speed of the transition effect.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat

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

    slide.getSlideShowTransition().setAdvanceOnClick(True)
    slide.getSlideShowTransition().setAdvanceAfter(True)
    slide.getSlideShowTransition().setAdvanceAfterTime(2000)  # In milliseconds.

    observed = [slide.getSlideShowTransition().getAdvanceAfter(), slide.getSlideShowTransition().getAdvanceAfterTime()]
    presentation.save(str(output / "set_transition_duration.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "set_transition_duration.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```
