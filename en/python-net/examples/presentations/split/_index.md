---
title: "Split Presentations"
type: docs
weight: 40
url: /python-net/examples/presentations/split/
description: "Split a deck into one file per slide, an inclusive slide range, and one file for each section matching a name."
---

Split a deck into one file per slide, an inclusive slide range, and one file for each section matching a name.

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

The default range is slides 2–3. For another run, rename `output` or use a new extracted folder. Add `--range 1 2 --section Review` to your platform’s `example.py` command to select slides 1–2. Numbers are one-based. Duplicate section names produce separate files. A prefix derived from the slide or matching section number keeps filenames distinct even when their labels sanitize to the same text.

```python
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re

import aspose.slides as slides


def filename_suffix(label):
    return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")[:50] or "untitled"


def save_selection(selected_slides, path):
    with slides.Presentation() as split:
        for slide in selected_slides:
            split.slides.add_clone(slide)
        split.slides.remove_at(0)
        split.save(str(path), slides.export.SaveFormat.PPTX)


parser = argparse.ArgumentParser(description="Split the North fixture into new PPTX files.")
parser.add_argument("--range", type=int, nargs=2, default=(2, 3), metavar=("FIRST", "LAST"),
                    help="one-based, inclusive slide range")
parser.add_argument("--section", default="Review", help="exact name of the section to extract")
args = parser.parse_args()

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    slides.License().set_license(license_path)

source = Path("fixtures/north.pptx")
before = sha256(source.read_bytes()).hexdigest()
output = Path("output")
with slides.Presentation(str(source)) as deck:
    first, last = args.range
    if not 1 <= first <= last <= len(deck.slides):
        parser.error(f"select a nonempty range between 1 and {len(deck.slides)}")

    sections = [list(section.get_slides_list_of_section()) for section in deck.sections
                if section.name == args.section]
    if not sections or any(not selected for selected in sections):
        parser.error(f"no nonempty section selection for {args.section!r}")

    selections = {
        f"slide-{index:03d}-{filename_suffix(slide.name or '')}.pptx": [slide]
        for index, slide in enumerate(deck.slides, 1)
    }
    selections[f"range-{first:03d}-{last:03d}.pptx"] = [
        deck.slides[index] for index in range(first - 1, last)
    ]
    for index, selected in enumerate(sections, 1):
        selections[f"section-{index:03d}-{filename_suffix(args.section)}.pptx"] = selected
    try:
        output.mkdir()
    except FileExistsError:
        raise SystemExit("Rename output or run from a new extracted folder.") from None
    for filename, selected in selections.items():
        save_selection(selected, output / filename)

files = {}
for filename in selections:
    with slides.Presentation(str(output / filename)) as split:
        files[filename] = [shape.text_frame.text for slide in split.slides for shape in slide.shapes
                           if shape.name == "Example title"]
report = {
    "files": files,
    "input_unchanged": sha256(source.read_bytes()).hexdigest() == before,
    "evaluation_marker_present": any("evaluation version limitation" in text
                                     for titles in files.values() for text in titles),
}
(output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(f"Saved {len(files)} files in {output}.")
```

## Expected results

`output/` contains six PPTX files for the default arguments. Open `range-002-003.pptx` to check slides 2 and 3. The two `Review` sections produce separate files. The JSON report lists the titles reopened from each file.

The program validates the requested range and section before writing files. An invalid range or a section selection with no slides exits with an argument error.

See also [Clone slides](/slides/python-net/clone-slides/), [Work with sections](/slides/python-net/slide-section/).
