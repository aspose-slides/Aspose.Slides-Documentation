---
title: "Replace Presentation Fonts"
type: docs
weight: 20
url: /python-net/examples/fonts-text/replace-fonts/
description: "Replace a named font in a presentation and inspect the font settings after reopening."
---

Replace a named font in a presentation and inspect the font settings after reopening.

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
import json
import os
from pathlib import Path

import aspose.slides as slides
import pypdfium2 as pdfium


def snapshot(deck):
    text = {shape.name: shape.text_frame.paragraphs[0] for shape in deck.slides[0].shapes}
    theme = deck.masters[0].theme_manager.override_theme.font_scheme.minor.latin_font
    return {"explicit_font": text["explicit"].portions[0].portion_format.latin_font.font_name,
            "paragraph_font": text["paragraph-default"].paragraph_format.default_portion_format.latin_font.font_name,
            "theme_reference": text["theme"].portions[0].portion_format.latin_font.font_name,
            "theme_minor_latin": theme.font_name, "explicit_text": text["explicit"].text,
            "paragraph_text": text["paragraph-default"].text}


def main():
    parser = argparse.ArgumentParser(description="Replace explicit and paragraph default font references.")
    parser.parse_args()
    source = Path("fixtures/font-references.pptx")
    font = Path("fonts/NotoSans-Regular.ttf")
    for required in (source, font):
        if not required.is_file():
            parser.error(f"Missing required input: {required}")
    output = Path("output")
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        parser.error("Use a fresh directory or empty the output folder before running the example.")

    license_path = os.environ.get("ASPOSE_LICENSE_PATH")
    if license_path:
        slides.License().set_license(license_path)
    slides.FontsLoader.load_external_fonts([str(font.parent.resolve())])

    result = output / "revised-fonts.pptx"
    try:
        with slides.Presentation(str(source)) as deck:
            before = snapshot(deck)
            deck.fonts_manager.replace_font(slides.FontData("Arial"), slides.FontData("Noto Sans"))
            output.mkdir(exist_ok=True)
            deck.save(str(result), slides.export.SaveFormat.PPTX)

        with slides.Presentation(str(result)) as deck:
            after = snapshot(deck)
            pdf_options = slides.export.PdfOptions()
            pdf_options.default_regular_font = "Noto Sans"
            deck.save(str(output / "preview.pdf"), slides.export.SaveFormat.PDF, pdf_options)
    finally:
        slides.FontsLoader.clear_cache()

    with pdfium.PdfDocument(output / "preview.pdf") as document, closing(document[0]) as page:
        with closing(page.render(scale=1)) as bitmap:
            bitmap.to_pil().save(output / "preview.png")

    report = {**after, "original_explicit_font": before["explicit_font"],
              "original_paragraph_font": before["paragraph_font"],
              "theme_minor_latin_before": before["theme_minor_latin"],
              "theme_minor_latin_after": after["theme_minor_latin"],
              "evaluation_text_truncated": "evaluation version limitation" in after["explicit_text"]}
    (output / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
```

## Expected results

The report shows `Noto Sans` in the explicit run and paragraph default that previously named Arial. The inherited theme reference `+mn-lt` still points to the master’s minor Latin font. Changing a theme font scheme is a separate edit and affects inherited text. Open `preview.pdf` or `preview.png` to check spacing and line breaks, since different font metrics can change the layout.

The report is `output/report.json`. See the [Python developer guide](/slides/python-net/font-replacement/) for related operations.
