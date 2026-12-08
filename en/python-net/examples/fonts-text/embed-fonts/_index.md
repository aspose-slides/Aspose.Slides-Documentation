---
title: "Embed Fonts in a Presentation"
type: docs
weight: 40
url: /python-net/examples/fonts-text/embed-fonts/
description: "Embed all or only the used characters of a redistributable font in a PowerPoint file."
---

Embed all or only the used characters of a redistributable font in a PowerPoint file.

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
from zipfile import ZipFile

import aspose.slides as slides
import pypdfium2 as pdfium


FONT = "Noto Sans"
TEXT = "Embedded Noto Sans: Zürich"


def embedded_payload_bytes(path):
    with ZipFile(path) as pptx:
        return sum(pptx.getinfo(name).file_size for name in pptx.namelist() if name.startswith("ppt/fonts/"))


def main():
    parser = argparse.ArgumentParser(description="Embed the complete or used characters of a redistributable font.")
    parser.parse_args()
    font_file = Path("fonts/NotoSans-Regular.ttf")
    if not font_file.is_file():
        parser.error(f"Missing required input: {font_file}")
    output = Path("output")
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        parser.error("Use a fresh directory or empty the output folder before running the example.")

    license_path = os.environ.get("ASPOSE_LICENSE_PATH")
    if license_path:
        slides.License().set_license(license_path)
    font_bytes = font_file.read_bytes()
    folder = font_file.parent.resolve()
    slides.FontsLoader.load_external_fonts([str(folder)])
    full = output / "full-font.pptx"
    subset = output / "subset-font.pptx"
    try:
        output.mkdir(exist_ok=True)
        for filename, rule in ((full, slides.export.EmbedFontCharacters.ALL),
                               (subset, slides.export.EmbedFontCharacters.ONLY_USED)):
            with slides.Presentation() as deck:
                level = deck.fonts_manager.get_font_embedding_level(font_bytes, FONT)
                if level != int(slides.EmbeddingLevel.INSTALLABLE):
                    parser.error("Use the licensed example font with installable embedding permissions.")
                deck.slide_size.set_size(640, 360, slides.SlideSizeScaleType.DO_NOT_SCALE)
                shape = deck.slides[0].shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 36, 105, 568, 135)
                shape.add_text_frame(TEXT)
                fmt = shape.text_frame.paragraphs[0].portions[0].portion_format
                fmt.latin_font = slides.FontData(FONT)
                fmt.font_height = 28
                deck.fonts_manager.add_embedded_font(font_bytes, rule)
                deck.save(str(filename), slides.export.SaveFormat.PPTX)
    finally:
        slides.FontsLoader.clear_cache()

    registered = any(Path(name).resolve() == folder for name in slides.FontsLoader.get_font_folders())
    with slides.Presentation(str(full)) as deck:
        names_full = [font.font_name for font in deck.fonts_manager.get_embedded_fonts()]
        saved_text = deck.slides[0].shapes[0].text_frame.text
        pdf_options = slides.export.PdfOptions()
        pdf_options.default_regular_font = FONT
        deck.save(str(output / "preview.pdf"), slides.export.SaveFormat.PDF, pdf_options)
    with slides.Presentation(str(subset)) as deck:
        names_subset = [font.font_name for font in deck.fonts_manager.get_embedded_fonts()]

    with pdfium.PdfDocument(output / "preview.pdf") as document, closing(document[0]) as page:
        with closing(page.render(scale=1)) as bitmap:
            bitmap.to_pil().save(output / "preview.png")

    full_bytes, subset_bytes = embedded_payload_bytes(full), embedded_payload_bytes(subset)
    report = {"embedded_full": names_full, "embedded_subset": names_subset, "saved_text": saved_text,
              "full_font_bytes": full_bytes, "subset_font_bytes": subset_bytes, "subset_is_smaller": subset_bytes < full_bytes,
              "application_font_folder_registered_on_reopen": registered,
              "evaluation_text_truncated": "evaluation version limitation" in saved_text}
    (output / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
```

## Expected results

The program writes `full-font.pptx` and `subset-font.pptx`, clears the application font cache and lists the embedded families after reopening. `preview.pdf` and `preview.png` come from the reopened full-font file. The subset takes fewer bytes and suits a fixed deck. A later edit that adds characters may require the full font. Check both the font license and its embedding permission bits before embedding any other font. The included Noto Sans is licensed under the SIL Open Font License.

The report is `output/report.json`. See the [Python developer guide](/slides/python-net/embedded-font/) for related operations.
