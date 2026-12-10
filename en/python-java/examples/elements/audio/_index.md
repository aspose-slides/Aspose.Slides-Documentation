---
title: Audio
type: docs
weight: 70
url: /python-java/examples/elements/audio/
keywords:
- code example
- audio
- audio frame
- add audio
- access audio
- remove audio
- audio playback
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Use Aspose.Slides for Python via Java to add, access, remove, and configure audio frames in PowerPoint and OpenDocument presentations."
---

This article demonstrates how to embed audio frames and control playback using **Aspose.Slides for Python via Java**. The following examples show basic audio operations.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

## **Add an Audio Frame**

Embed the bundled WAV tone in an audio frame.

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
from java.io import ByteArrayInputStream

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
    audio_data = (ROOT / "fixtures/tone.wav").read_bytes()
    audio_stream = ByteArrayInputStream(jpype.JArray(jpype.JByte)(audio_data))

    # Embed the WAV data in the presentation.
    audio_frame = slide.getShapes().addAudioFrameEmbedded(50, 50, 100, 100, audio_stream)
    audio_stream.close()

    observed = bytes(audio_frame.getEmbeddedAudio().getBinaryData()) == audio_data
    presentation.save(str(output / "add_an_audio_frame.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "add_an_audio_frame.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Access an Audio Frame**

This code retrieves the first audio frame on a slide.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import AudioFrame, License, Presentation, SaveFormat
from java.io import ByteArrayInputStream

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
    audio_data = (ROOT / "fixtures/tone.wav").read_bytes()
    audio_stream = ByteArrayInputStream(jpype.JArray(jpype.JByte)(audio_data))
    slide.getShapes().addAudioFrameEmbedded(50, 50, 100, 100, audio_stream)
    audio_stream.close()

    # Access the first audio frame on the slide.
    first_audio = None
    for shape in slide.getShapes():
        if isinstance(shape, AudioFrame):
            first_audio = shape
            break

    if first_audio is None:
        print("The slide contains no audio frames.")

    observed = bytes(first_audio.getEmbeddedAudio().getBinaryData()) == audio_data
    presentation.save(str(output / "access_an_audio_frame.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "access_an_audio_frame.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove an Audio Frame**

Delete a previously added audio frame.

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
from java.io import ByteArrayInputStream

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
    audio_data = (ROOT / "fixtures/tone.wav").read_bytes()
    audio_stream = ByteArrayInputStream(jpype.JArray(jpype.JByte)(audio_data))
    audio_frame = slide.getShapes().addAudioFrameEmbedded(50, 50, 100, 100, audio_stream)
    audio_stream.close()

    # Remove the audio frame.
    slide.getShapes().remove(audio_frame)

    observed = slide.getShapes().size()
    presentation.save(str(output / "remove_an_audio_frame.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_an_audio_frame.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Set Audio Playback**

Configure the audio frame to play automatically when the slide appears.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import AudioPlayModePreset, License, Presentation, SaveFormat
from java.io import ByteArrayInputStream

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
    audio_data = (ROOT / "fixtures/tone.wav").read_bytes()
    audio_stream = ByteArrayInputStream(jpype.JArray(jpype.JByte)(audio_data))
    audio_frame = slide.getShapes().addAudioFrameEmbedded(50, 50, 100, 100, audio_stream)
    audio_stream.close()

    # Play automatically when the slide appears.
    audio_frame.setPlayMode(AudioPlayModePreset.Auto)

    observed = audio_frame.getPlayMode() == AudioPlayModePreset.Auto
    presentation.save(str(output / "set_audio_playback.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "set_audio_playback.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```
