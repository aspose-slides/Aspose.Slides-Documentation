---
title: "Extract Slide Text and Notes"
type: docs
weight: 10
url: /python-net/examples/content-extraction/text-notes/
description: "Read editable text boxes, grouped text and speaker notes from a PPTX into UTF-8 JSON."
---

Read editable text boxes, grouped text and speaker notes from a PPTX into UTF-8 JSON.

## Run the example

Download and extract [example.zip](example.zip). The archive includes the editable input presentation and the complete script.

Follow [Run the Python Examples](/slides/python-net/examples/getting-started/) for the Windows or Debian 12 commands and the native prerequisites. Use the supplied `requirements.txt` to install the pinned `aspose.slides==26.11.0` package. Run `example.py` with your virtual environment’s Python from the extracted project directory. Pass an optional PPTX argument to use another presentation. Set `ASPOSE_LICENSE_PATH` to an authorized license file for full text. Evaluation mode can truncate text in the report. Before each run, start in a fresh directory or empty `output`. The program refuses to reuse a nonempty output folder.

```python
import argparse
import json
import os
from pathlib import Path

import aspose.slides as slides


def walk(shapes):
    for shape in shapes:
        if isinstance(shape, slides.GroupShape):
            yield from walk(shape.shapes)
        else:
            yield shape


def main():
    parser = argparse.ArgumentParser(description="Extract editable text and speaker notes.")
    parser.add_argument("input", nargs="?", type=Path, default=Path("fixtures/extraction.pptx"))
    parser.add_argument("--exclude-hidden", action="store_true")
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error(f"Input PPTX does not exist: {args.input}")
    output = Path("output")
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        parser.error("Use a fresh directory or empty the output folder before running the example.")

    license_path = os.environ.get("ASPOSE_LICENSE_PATH")
    if license_path:
        slides.License().set_license(license_path)

    rows = []
    with slides.Presentation(str(args.input)) as deck:
        for number, slide in enumerate(deck.slides, 1):
            if slide.hidden and args.exclude_hidden:
                continue
            text = []
            for shape in walk(slide.shapes):
                if isinstance(shape, slides.AutoShape) and shape.text_frame is not None:
                    value = shape.text_frame.text
                    if value and value.strip():
                        text.append(value)
            notes_slide = slide.notes_slide_manager.notes_slide
            notes = notes_slide.notes_text_frame if notes_slide is not None else None
            rows.append({"number": number, "hidden": slide.hidden, "text": text,
                         "notes": (notes.text or "") if notes is not None else ""})

    truncated = any("evaluation version limitation" in value
                    for row in rows for value in [*row["text"], row["notes"]])
    report = {"presentation": args.input.name, "evaluation_text_truncated": truncated, "slides": rows}
    output.mkdir(exist_ok=True)
    (output / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
```

## Expected results

The report includes all six slides, including a hidden slide and an empty slide. Slide numbers are one-based positions in the deck. Append `--exclude-hidden` to the platform-specific virtual-environment run command above to omit hidden slides while keeping the remaining positions. Empty text boxes are omitted. The `text` array follows shape and group traversal order. This order can differ from the visual or accessibility reading order. The example reads editable text from AutoShapes. Use the table and chart recipes for their separate content models. Text inside pictures requires OCR.

The report is saved as `output/report.json`. Read more in the [Python developer guide](/slides/python-net/presentation-notes/).
