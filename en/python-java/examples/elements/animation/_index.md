---
title: Animation
type: docs
weight: 100
url: /python-java/examples/elements/animation/
keywords:
- code example
- animation
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Explore Aspose.Slides for Python via Java animation examples: add, access, remove, and sequence effects in PPT, PPTX, and ODP presentations."
---

This article demonstrates how to create simple animations and manage their sequence using **Aspose.Slides for Python via Java**.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

## **Add an Animation**

Create a rectangle shape and apply a fade effect triggered on click.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import EffectSubtype, EffectTriggerType, EffectType, License, Presentation, SaveFormat, ShapeType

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

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 50, 100, 100)

    # Apply a fade effect.
    sequence = slide.getTimeline().getMainSequence()
    effect = sequence.addEffect(shape, EffectType.Fade, EffectSubtype.None_, EffectTriggerType.OnClick)

    observed = [effect.getType(), sequence.getCount()]
    presentation.save(str(output / "add_an_animation.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "add_an_animation.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Access an Animation**

Retrieve the first animation effect from the slide timeline.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import EffectSubtype, EffectTriggerType, EffectType, License, Presentation, SaveFormat, ShapeType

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

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 50, 100, 100)
    slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None_, EffectTriggerType.OnClick)

    # Access the first animation effect.
    effect = slide.getTimeline().getMainSequence().get_Item(0)
    print("Effect type:", effect.getType())

    observed = [effect.getType(), effect.getTargetShape().getShapeType() == ShapeType.Rectangle]
    presentation.save(str(output / "access_an_animation.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "access_an_animation.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove an Animation**

Remove an animation effect from the sequence.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import EffectSubtype, EffectTriggerType, EffectType, License, Presentation, SaveFormat, ShapeType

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

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 50, 100, 100)
    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None_, EffectTriggerType.OnClick)

    # Remove the effect.
    slide.getTimeline().getMainSequence().remove(effect)

    observed = slide.getTimeline().getMainSequence().getCount()
    presentation.save(str(output / "remove_an_animation.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_an_animation.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Sequence Animations**

Add multiple effects and control the order in which the animations occur.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import EffectSubtype, EffectTriggerType, EffectType, License, Presentation, SaveFormat, ShapeType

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

    shape1 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 50, 100, 100)
    shape2 = slide.getShapes().addAutoShape(ShapeType.Ellipse, 200, 50, 100, 100)

    sequence = slide.getTimeline().getMainSequence()
    sequence.addEffect(shape1, EffectType.Fly, EffectSubtype.Bottom, EffectTriggerType.OnClick)
    sequence.addEffect(shape2, EffectType.Fly, EffectSubtype.Bottom, EffectTriggerType.OnClick)

    observed = [int(sequence.get_Item(index).getTargetShape().getX()) for index in range(sequence.getCount())]
    presentation.save(str(output / "sequence_animations.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "sequence_animations.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```
