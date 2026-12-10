---
title: ActiveX
type: docs
weight: 200
url: /python-java/examples/elements/activex/
keywords:
- code example
- ActiveX
- ActiveX control
- ActiveX properties
- PowerPoint
- presentation
- Python
- Java
- Aspose.Slides
description: "Use Aspose.Slides for Python via Java to add, access, remove, and configure ActiveX controls in PowerPoint presentations with practical code examples."
---

This article demonstrates how to add, access, remove, and configure ActiveX controls in a presentation using **Aspose.Slides for Python via Java**.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

These examples inspect control data in PPTM. Using the control requires a compatible PowerPoint environment.

## **Add an ActiveX Control**

Insert a Windows Media Player control on the first slide and save the presentation as a PPTM file.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import ControlType, License, Presentation, SaveFormat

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

    # Add a Windows Media Player control.
    control = slide.getControls().addControl(ControlType.WindowsMediaPlayer, 50, 50, 100, 50)
    control.getProperties().set_Item("autoStart", "false")

    observed = str(control.getProperties().get_Item("autoStart"))
    presentation.save(str(output / "add_an_activex_control.pptm"), SaveFormat.Pptm)
finally:
    presentation.dispose()

(output / "add_an_activex_control.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Access an ActiveX Control**

Read the name and automatic playback setting of the first ActiveX control on the slide.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import ControlType, License, Presentation, SaveFormat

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
    control = slide.getControls().addControl(ControlType.WindowsMediaPlayer, 50, 50, 100, 50)
    control.getProperties().set_Item("autoStart", "false")
    print(control.getName(), control.getProperties().get_Item("autoStart"))

    observed = str(control.getName())
    presentation.save(str(output / "access_an_activex_control.pptm"), SaveFormat.Pptm)
finally:
    presentation.dispose()

(output / "access_an_activex_control.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove an ActiveX Control**

Delete the first ActiveX control from the slide and save the modified presentation.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import ControlType, License, Presentation, SaveFormat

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
    control = slide.getControls().addControl(ControlType.WindowsMediaPlayer, 50, 50, 100, 50)
    control.getProperties().set_Item("autoStart", "false")
    slide.getControls().removeAt(0)

    observed = slide.getControls().size()
    presentation.save(str(output / "remove_an_activex_control.pptm"), SaveFormat.Pptm)
finally:
    presentation.dispose()

(output / "remove_an_activex_control.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Set ActiveX Properties**

Add a Windows Media Player control, disable automatic playback, and hide its playback controls. Use [ControlPropertiesCollection.set_Item](https://reference.aspose.com/slides/python-java/aspose.slides/controlpropertiescollection/#set_Item) to assign property values as strings.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import ControlType, License, Presentation, SaveFormat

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

    # Add a Windows Media Player control and configure its properties.
    control = slide.getControls().addControl(ControlType.WindowsMediaPlayer, 50, 50, 150, 50)
    properties = control.getProperties()
    properties.set_Item("autoStart", "false")
    properties.set_Item("uiMode", "none")

    observed = [str(properties.get_Item(key)) for key in ("autoStart", "uiMode")]
    presentation.save(str(output / "set_activex_properties.pptm"), SaveFormat.Pptm)
finally:
    presentation.dispose()

(output / "set_activex_properties.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```
