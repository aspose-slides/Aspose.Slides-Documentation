---
title: "Find and Replace Text Across a Deck"
type: docs
weight: 10
url: /python-net/examples/fonts-text/find-replace/
description: "Replace literal text and regex matches in slide shapes, grouped text, and table cells."
---

Replace literal text and regex matches in slide shapes, grouped text, and table cells.

## Run the example

Download and extract [example.zip](example.zip).

Use CPython 3.12.2 on Windows x64 or CPython 3.12.16 on Debian 12 x64. The [Python setup guide](/slides/python-net/examples/getting-started/)
lists Debian native prerequisites and explains how to supply an authorized `ASPOSE_LICENSE_PATH`.
Run the applicable commands from the extracted directory.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe example.py --include-masters
```

Debian 12, after installing the native packages from the setup guide:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python example.py --include-masters
```

The requirements pin `aspose.slides==26.11.0`. The bundle includes the needed files and redistributable fonts with their notices. For a repeat run, empty `output` or start in a fresh directory. The program refuses to reuse a populated output folder.

## Complete program

```python
import argparse
import json
import os
from pathlib import Path

import aspose.slides as slides


def text_frames(shapes):
    for shape in shapes:
        if isinstance(shape, slides.GroupShape):
            yield from text_frames(shape.shapes)
        elif isinstance(shape, slides.AutoShape) and shape.text_frame is not None:
            yield shape.name, shape.text_frame
        elif isinstance(shape, slides.Table):
            for row in shape.rows:
                for cell in row:
                    row_number, column = cell.first_row_index + 1, cell.first_column_index + 1
                    yield f"{shape.name}:{row_number},{column}", cell.text_frame


def main():
    parser = argparse.ArgumentParser(description="Replace literal text and a regex in editable PowerPoint text.")
    parser.add_argument("input", nargs="?", type=Path, default=Path("fixtures/release-plan.pptx"))
    parser.add_argument("--find", default="PLAN")
    parser.add_argument("--replace", default="DONE")
    parser.add_argument("--pattern", default=r"\b2025\b")
    parser.add_argument("--regex-replacement", default="2026")
    parser.add_argument("--include-masters", action="store_true")
    args = parser.parse_args()
    for required in (args.input, Path("fonts/NotoSans-Regular.ttf")):
        if not required.is_file():
            parser.error(f"Missing required input: {required}")
    output = Path("output")
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        parser.error("Use a fresh directory or empty the output folder before running the example.")

    license_path = os.environ.get("ASPOSE_LICENSE_PATH")
    if license_path:
        slides.License().set_license(license_path)
    slides.FontsLoader.load_external_fonts([str(Path("fonts").resolve())])
    result = output / "revised.pptx"
    changed = 0
    options = slides.TextSearchOptions()
    options.case_sensitive = True
    try:
        with slides.Presentation(str(args.input)) as deck:
            pages = list(deck.slides)
            if args.include_masters:
                pages.extend(deck.masters)
            for page in pages:
                for _, frame in text_frames(page.shapes):
                    old = frame.text
                    frame.replace_text(args.find, args.replace, options, None)
                    frame.replace_regex(args.pattern, args.regex_replacement)
                    changed += frame.text != old
            output.mkdir(exist_ok=True)
            deck.save(str(result), slides.export.SaveFormat.PPTX)

        with slides.Presentation(str(result)) as deck:
            page = deck.slides[0]
            content = dict(text_frames(page.shapes))
            master = dict(text_frames(deck.masters[0].shapes))
            notes_slide = page.notes_slide_manager.notes_slide
            notes = notes_slide.notes_text_frame.text if notes_slide is not None else ""
            status = content.get("status")
            italic = (any(portion.text == "review" and portion.portion_format.font_italic == slides.NullableBool.TRUE
                          for paragraph in status.paragraphs for portion in paragraph.portions)
                      if status is not None else False)
            values = {name: frame.text for name, frame in content.items()}
            report = {"changed_frames": changed, "status_text": values.get("status"),
                      "group_text": values.get("group status"), "table_text": values.get("summary:1,1"),
                      "untouched_text": values.get("summary:1,2"), "notes_text": notes,
                      "master_text": master["master status"].text if "master status" in master else None,
                      "review_suffix_italic": italic,
                      "evaluation_text_truncated": any("evaluation version limitation" in (value or "")
                                                       for value in values.values())}
    finally:
        slides.FontsLoader.clear_cache()
    (output / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
```

## Expected results

The search joins text across portions. The editable fixture splits `PLAN` and `2025` across runs. With `--include-masters`, the example updates four text frames, including a master text box. Remove that flag for slide-local edits. The program leaves speaker notes and layouts outside the search. It retains the italic style of the untouched `review` suffix and saves a separate PPTX. Inspect a replacement when it spans runs with different formatting, because the replacement can inherit the first run’s style. The regex uses .NET syntax. Evaluation can shorten the original input text before matching.

The report is `output/report.json`. See the [Python developer guide](/slides/python-net/search-and-replace-text/) for related operations.
