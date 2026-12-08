---
title: "Load Fonts and Configure Fallback"
type: docs
weight: 30
url: /python-net/examples/fonts-text/custom-fonts/
description: "Load fonts from an application folder and review substitutions before rendering."
---

Load fonts from an application folder and review substitutions before rendering.

## Run the example

Download and extract [example.zip](example.zip).

Use CPython 3.12.2 on Windows x64 or CPython 3.12.16 on Debian 12 x64. The [Python setup guide](/slides/python-net/examples/getting-started/)
lists Debian native prerequisites and explains how to supply an authorized `ASPOSE_LICENSE_PATH`.
Run the applicable commands from the extracted directory.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe example.py
```

Debian 12, after installing the native packages from the setup guide:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python example.py
```

The requirements pin `aspose.slides==26.11.0`. The preview examples export a PDF with Aspose.Slides and rasterize the first page with PDFium (`pypdfium2==5.15.2`) and Pillow (`13.0.0`). This path retains configured glyphs where the tested Debian native thumbnail renderer displayed boxes. The bundle includes the needed files and redistributable fonts with their notices. For a repeat run, empty `output` or start in a fresh directory. The program refuses to reuse a populated output folder.

## Complete program

```python
import argparse
from contextlib import closing
from io import BytesIO
import json
import os
from pathlib import Path
import struct

import aspose.slides as slides
import pypdfium2 as pdfium


FONT_FILES = {
    "Noto Sans": "NotoSans-Regular.ttf",
    "Noto Naskh Arabic": "NotoNaskhArabic-Regular.ttf",
    "Noto Sans CJK SC": "NotoSansCJKsc-Regular.otf",
}
MISSING = "Demo Unavailable Family 42"
LABELS = ["Café, Zürich", "مرحبا بالعالم", "中文演示"]
LATIN_MARKS = "\u0301\u0308\u00b4\u00a8"  # Combining and spacing acute and diaeresis.


def prepare_text(deck, latin_family):
    deck.slide_size.set_size(640, 360, slides.SlideSizeScaleType.DO_NOT_SCALE)
    for index, label in enumerate(LABELS):
        shape = deck.slides[0].shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 35, 45 + 80 * index, 565, 65)
        shape.fill_format.fill_type = slides.FillType.NO_FILL
        shape.line_format.fill_format.fill_type = slides.FillType.NO_FILL
        shape.add_text_frame(label)
        text = shape.text_frame.paragraphs[0].portions[0].portion_format
        text.fill_format.fill_type = slides.FillType.SOLID
        text.fill_format.solid_fill_color.color = "black"
        text.font_height = 28
        text.latin_font = slides.FontData(latin_family if index == 0 else "Noto Sans")
        text.complex_script_font = slides.FontData("Noto Sans")
        text.east_asian_font = slides.FontData("Noto Sans")


def set_substitution(manager):
    substitutions = slides.FontSubstRuleCollection()
    substitutions.add(slides.FontSubstRule(slides.FontData(MISSING), slides.FontData("Noto Sans"),
                                          slides.FontSubstCondition.WHEN_INACCESSIBLE))
    manager.font_subst_rule_list = substitutions


def sfnt_family(font_bytes):
    """Read the family name from a TrueType or OpenType font's Unicode name records."""
    data = bytes(font_bytes)
    if data[:4] not in (b"\x00\x01\x00\x00", b"OTTO", b"true"):
        return None
    table_count, = struct.unpack_from(">H", data, 4)
    for index in range(table_count):
        tag, offset, size = struct.unpack_from(">4s4xII", data, 12 + 16 * index)
        if tag != b"name":
            continue
        table = data[offset:offset + size]
        _, count, storage = struct.unpack_from(">HHH", table)
        names = []
        for record in range(count):
            platform, _, language, name_id, length, location = struct.unpack_from(">HHHHHH", table, 6 + 12 * record)
            if platform in (0, 3) and name_id in (1, 16):
                start = storage + location
                family = table[start:start + length].decode("utf-16-be")
                names.append((name_id != 16, language not in (0, 0x0409), family))
        return min(names)[2] if names else None
    return None


def rendering_input(font_file):
    with slides.Presentation() as deck, BytesIO() as stream:
        prepare_text(deck, "Noto Sans")
        # Include the marks when subsetting, then discard this staging slide before export.
        staging = deck.slides.add_empty_slide(deck.slides[0].layout_slide)
        staging.hidden = True
        shape = staging.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 35, 35, 500, 100)
        shape.add_text_frame(LATIN_MARKS)
        shape.text_frame.paragraphs[0].portions[0].portion_format.latin_font = slides.FontData("Noto Sans")
        deck.fonts_manager.add_embedded_font(font_file.read_bytes(), slides.export.EmbedFontCharacters.ONLY_USED)
        deck.save(stream, slides.export.SaveFormat.PPTX)
        return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description="Load local fonts and audit substitutions before rendering.")
    parser.parse_args()
    fonts = Path("fonts")
    for filename in FONT_FILES.values():
        if not (fonts / filename).is_file():
            parser.error(f"Missing required input: {fonts / filename}")
    output = Path("output")
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        parser.error("Use a fresh directory or empty the output folder before running the example.")

    license_path = os.environ.get("ASPOSE_LICENSE_PATH")
    if license_path:
        slides.License().set_license(license_path)
    slides.FontsLoader.load_external_fonts([str(fonts.resolve())])
    try:
        with slides.Presentation() as diagnostic:
            manager = diagnostic.fonts_manager
            for family, filename in FONT_FILES.items():
                loaded = manager.get_font_bytes(slides.FontData(family), slides.FontStyleType.REGULAR)
                if loaded is None or bytes(loaded) != (fonts / filename).read_bytes():
                    parser.error(f"Loaded font bytes differ from the bundled font: {family}")

            prepare_text(diagnostic, MISSING)
            resolved = manager.get_font_bytes(slides.FontData(MISSING), slides.FontStyleType.REGULAR)
            selected_family = sfnt_family(resolved) if resolved else None
            if resolved and selected_family is None:
                parser.error("Cannot identify the family returned for the demonstration font request.")
            if selected_family and selected_family.casefold() == MISSING.casefold():
                parser.error(f"The demonstration family is unexpectedly available: {MISSING}")
            found = {item.original_font_name: item.substituted_font_name for item in manager.get_substitutions()}
            set_substitution(manager)
            observed = {item.original_font_name: item.substituted_font_name for item in manager.get_substitutions()}

        # Keep the explicitly configured rendering copy separate from the diagnostics.
        data = rendering_input(fonts / FONT_FILES["Noto Sans"])
        with BytesIO(data) as stream, slides.Presentation(stream) as saved:
            saved.slides.remove_at(1)
            manager = saved.fonts_manager
            fallback = slides.FontFallBackRulesCollection()
            fallback.add(slides.FontFallBackRule(0x0600, 0x06FF, "Noto Naskh Arabic"))
            fallback.add(slides.FontFallBackRule(0xFB50, 0xFDFF, "Noto Naskh Arabic"))
            fallback.add(slides.FontFallBackRule(0xFE70, 0xFEFF, "Noto Naskh Arabic"))
            fallback.add(slides.FontFallBackRule(0x4E00, 0x9FFF, "Noto Sans CJK SC"))
            manager.font_fall_back_rules_collection = fallback
            pdf = slides.export.PdfOptions()
            pdf.default_regular_font = "Noto Sans"
            pdf.embed_true_type_fonts_for_ascii = True
            output.mkdir(exist_ok=True)
            saved.save(str(output / "fallback.pdf"), slides.export.SaveFormat.PDF, pdf)
            saved.save(str(output / "source.pptx"), slides.export.SaveFormat.PPTX)
            saved_text = "   ".join(shape.text_frame.text for shape in saved.slides[0].shapes
                                    if isinstance(shape, slides.AutoShape))
    finally:
        slides.FontsLoader.clear_cache()

    with pdfium.PdfDocument(output / "fallback.pdf") as document, closing(document[0]) as page:
        with closing(page.render(scale=1)) as bitmap:
            bitmap.to_pil().save(output / "preview.png")

    report = {"missing_family": MISSING, "missing_family_reported": True,
              "family_from_resolved_font_bytes": selected_family,
              "native_substitution_reported": MISSING in found,
              "detected_default_replacement": found.get(MISSING), "configured_replacement": "Noto Sans",
              "diagnostic_after_rule": observed.get(MISSING), "rendering_latin_reference": "Noto Sans",
              "loaded_font_bytes_match": True, "fallback_fonts": ["Noto Naskh Arabic", "Noto Sans CJK SC"],
              "saved_text": saved_text, "evaluation_text_truncated": "evaluation version limitation" in saved_text}
    (output / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
```

## Expected results

The example verifies the loaded font bytes. It reads the family name from any font data returned for the deliberately unavailable family, so fallback bytes can be identified. It also records entries from `FontsManager.get_substitutions()` when provided. The native list included the missing family in the tested Windows setup and omitted it on Debian 12. The rendering copy sets Noto Sans explicitly and adds character-range rules for Arabic and CJK. With the tested 26.11.0 exporter, the Latin subset can omit the marks on `é` and `ü`. A temporary slide supplies those accent components to the subset. The program removes the temporary slide before saving the output files. Check `fallback.pdf` and `preview.png` for the Latin, Arabic, and Chinese text. The report contains substitution diagnostics for this presentation. The 26.11.0 Python binding cannot register a Python warning callback in this example. Run each independent font job in its own process, since loading fonts and clearing the cache affect the process.

The report is `output/report.json`. See the [Python developer guide](/slides/python-net/font-substitution/) for related operations.
