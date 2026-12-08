---
title: "Work with Presentation Streams"
type: docs
weight: 20
url: /python-net/examples/presentations/streams/
description: "Open a deck from a file stream or from bytes, then save it to an in-memory stream."
---

Open a deck from a file stream or from bytes, then save it to an in-memory stream.

## Download and run

[Download the complete example](example.zip) and extract it. Keep `fixtures/north.pptx` in the project directory. The ZIP includes these inputs.

Use CPython 3.12.2 on Windows x64 or CPython 3.12.16 on Debian 12 x64. The requirements file pins Aspose.Slides for Python via .NET 26.11.0. For full text, set `ASPOSE_LICENSE_PATH` to your valid license file before running the example. Evaluation mode can truncate slide text. See the [setup guide](/slides/python-net/examples/getting-started/).

Run from the extracted folder. To use the printed code, save it as `example.py` in that same folder.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe example.py
```

**Debian 12**

Install these native packages if needed.

```bash
sudo apt-get update
sudo apt-get install -y libgdiplus libicu72 libssl3 libfontconfig1 libfreetype6 libx11-6 libxext6 libxrender1 fonts-dejavu-core
```

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python example.py
```

## Example

Rewind the file stream to position 0 before passing it to `Presentation`. For in-memory data, wrap the bytes in `BytesIO`. Keep caller-owned streams open while the presentation uses them. This example disposes the presentation first, takes a copy of the saved bytes, and then closes the streams. Use a fresh output stream and rewind any stream you plan to read from its beginning.

```python
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path

import aspose.slides as slides


license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    slides.License().set_license(license_path)

source = Path("fixtures/north.pptx")
source_bytes = source.read_bytes()
source_hash = sha256(source_bytes).hexdigest()

with source.open("rb") as file_stream:
    file_stream.read(17)  # Simulate a reader that has already consumed the header.
    original_position = file_stream.tell()
    file_stream.seek(0)
    rewind_position = file_stream.tell()
    with slides.Presentation(file_stream) as deck:
        file_slide_count = len(deck.slides)
    file_stream_open = not file_stream.closed

with BytesIO(source_bytes) as memory_input, BytesIO() as memory_output:
    with slides.Presentation(memory_input) as deck:
        deck.save(memory_output, slides.export.SaveFormat.PPTX)
    memory_streams_open = not memory_input.closed and not memory_output.closed
    returned_bytes = memory_output.getvalue()

output = Path("output")
output.mkdir(exist_ok=True)
result = output / "roundtrip.pptx"
result.write_bytes(returned_bytes)
with BytesIO(returned_bytes) as reopened_stream:
    with slides.Presentation(reopened_stream) as deck:
        titles = [shape.text_frame.text for slide in deck.slides for shape in slide.shapes
                  if shape.name == "Example title"]
        report = {
            "positions": [original_position, rewind_position],
            "file_slide_count": file_slide_count,
            "roundtrip_slide_count": len(deck.slides),
            "titles": titles,
            "file_stream_open_after_presentation": file_stream_open,
            "memory_stream_open_after_presentation": memory_streams_open,
            "input_unchanged": sha256(source.read_bytes()).hexdigest() == source_hash,
            "evaluation_marker_present": any("evaluation version limitation" in text for text in titles),
        }
(output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(result)
```

## Expected results

`output/roundtrip.pptx` comes from the returned bytes. The report shows the initial and reset file positions, whether the caller-owned streams were still open after disposal, and the titles read back from the saved bytes.

See also [Open presentations](/slides/python-net/open-presentation/), [Save presentations](/slides/python-net/save-presentation/).
