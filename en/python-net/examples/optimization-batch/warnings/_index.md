---
title: "Diagnose Font Substitution and PDF Export Failures"
type: docs
weight: 60
url: /python-net/examples/optimization-batch/warnings/
description: "Export a presentation that requests a missing font, inspect the SDK’s font diagnostics, and record the exception from a corrupt presentation."
---

Export a presentation that requests a missing font, inspect the SDK’s font diagnostics, and record the exception from a corrupt presentation.

## Download and run

[Download the example](example.zip) and extract it. Keep the supplied `fixtures/` folder beside the script.

Use CPython 3.12.2 on Windows x64 or CPython 3.12.16 on Debian 12 x64. The requirements file pins Aspose.Slides for Python via .NET 26.11.0. For full text, set `ASPOSE_LICENSE_PATH` to your valid license file before running. Evaluation mode can truncate slide text. See the [setup guide](/slides/python-net/examples/getting-started/).

Run from the extracted folder. To use the printed code, save it as `example.py` in that folder.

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

The Python 26.11.0 binding rejects native warning callback assignment. Export a deck that requests a nonexistent font, then inspect the font manager’s substitution records. When no record is available for the requested font, read the family name from the TrueType or OpenType bytes resolved by the font manager. Catch conversion errors per file and discard incomplete output.

```python
import json
import os
from pathlib import Path
from struct import unpack_from

import aspose.slides as slides


FONT = "Example Missing Font 868741"


def font_family(font_bytes):
    # Read the Unicode family name from the TrueType or OpenType name table.
    data = bytes(font_bytes or b"")
    if data[:4] not in (b"\x00\x01\x00\x00", b"OTTO", b"true"):
        return None
    count, = unpack_from(">H", data, 4)
    for index in range(count):
        tag, offset, size = unpack_from(">4s4xII", data, 12 + 16 * index)
        if tag != b"name":
            continue
        table = data[offset:offset + size]
        _, records, storage = unpack_from(">HHH", table)
        names = []
        for record in range(records):
            platform, _, language, name_id, length, location = unpack_from(">6H", table, 6 + 12 * record)
            if platform in (0, 3) and name_id in (1, 16):
                start = storage + location
                family = table[start:start + length].decode("utf-16-be")
                names.append((name_id != 16, language not in (0, 0x0409), family))
        return min(names)[2] if names else None
    return None


def convert(source, destination):
    partial = destination.with_suffix(".part")
    try:
        with slides.Presentation(str(source)) as deck:
            title = deck.slides[0].shapes[0].text_frame
            # Request a deliberately nonexistent font on the synthetic fixture.
            requested = slides.FontData(FONT)
            title.paragraphs[0].portions[0].portion_format.latin_font = requested
            deck.save(str(partial), slides.export.SaveFormat.PDF)
            substitutions = [
                {"requested": item.original_font_name, "used": item.substituted_font_name}
                for item in deck.fonts_manager.get_substitutions()
            ]
            reported = next((item["used"] for item in substitutions if item["requested"] == FONT), None)
            if reported:
                resolved, evidence = reported, "export_substitutions"
            else:
                data = deck.fonts_manager.get_font_bytes(requested, slides.FontStyleType.REGULAR)
                resolved, evidence = font_family(data), "font_manager_bytes"
            observed = "evaluation version limitation" in title.text
        with partial.open("rb") as file:
            header = file.read(5)
            file.seek(max(0, partial.stat().st_size - 1024))
            if header != b"%PDF-" or b"%%EOF" not in file.read():
                raise ValueError("Export did not produce a complete PDF.")
        partial.replace(destination)
        return {"status": "completed", "error": None, "substitutions": substitutions, "evaluation": observed,
                "resolved_font": resolved, "font_resolution_source": evidence}
    except Exception as error:
        return {"status": "failed", "error": type(error).__name__, "substitutions": [], "evaluation": False,
                "resolved_font": None, "font_resolution_source": None}
    finally:
        partial.unlink(missing_ok=True)


license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    slides.License().set_license(license_path)
output = Path("output")
try:
    output.mkdir()
except FileExistsError:
    raise SystemExit("Rename output or run from a new extracted folder.") from None

valid = convert(Path("fixtures/font-fallback.pptx"), output / "font-fallback.pdf")
corrupt = convert(Path("fixtures/corrupt.pptx"), output / "corrupt.pdf")
substitutions = valid["substitutions"]
report = {
    "valid_status": valid["status"],
    "corrupt_status": corrupt["status"],
    "corrupt_error": corrupt["error"],
    "corrupt_output_absent": not (output / "corrupt.pdf").exists(),
    "substitutions": substitutions,
    "requested_font": FONT,
    "resolved_font": valid["resolved_font"],
    "font_resolution_source": valid["font_resolution_source"],
    "fallback_family_resolved": bool(valid["resolved_font"] and valid["resolved_font"].casefold() != FONT.casefold()),
    "evaluation_marker_present": valid["evaluation"],
}
(output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(output / "report.json")
```

## Expected results

The valid deck produces `output/font-fallback.pdf`. In `output/report.json`, `export_substitutions` means the SDK recorded the requested and replacement families after export. When there is no matching substitution record, `font_manager_bytes` identifies the family returned by the font manager. That lookup alone cannot confirm which font the PDF used.

The corrupt presentation records `corrupt_status: failed` and its exception type, and produces no PDF. Replacement fonts depend on the installed fonts. The script exits normally after recording this intentional failure; automation must inspect the report to determine each file’s outcome.

## Limitations

- This example does **not** capture general SDK rendering or export warnings. Aspose.Slides for Python via .NET 26.11.0 does not accept a Python implementation of its native warning callback.
- Font-manager lookup is a font-resolution diagnostic, not a substitute for an export warning or proof of the font embedded in the PDF.
- Conversion exceptions are reported separately from font diagnostics; they are failures, not recoverable warnings.


Rename `output` or start in a new extracted folder before running again.

See also [Inspect font substitution](/slides/python-net/font-substitution/), [Export PDF](/slides/python-net/convert-powerpoint-to-pdf/).
