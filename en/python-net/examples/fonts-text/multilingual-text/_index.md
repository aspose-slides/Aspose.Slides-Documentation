---
title: "Process Multilingual Text"
type: docs
weight: 50
url: /python-net/examples/fonts-text/multilingual-text/
description: "Format right-to-left Arabic, bidirectional text, and wrapped Chinese text with explicit script fonts."
---

Format right-to-left Arabic, bidirectional text, and wrapped Chinese text with explicit script fonts.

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


ARABIC = "مرحبا بالعالم"
MIXED = "النتائج 2026 (ABC)"
CHINESE = "中文演示文稿自动换行测试。保留全部文字并检查布局。"


def text_box(slide, name, value, x, y, width, height, rtl=False, cjk=False):
    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, y, width, height)
    shape.name = name
    shape.fill_format.fill_type = slides.FillType.NO_FILL
    shape.add_text_frame(value)
    frame = shape.text_frame.text_frame_format
    frame.wrap_text = slides.NullableBool.TRUE
    frame.autofit_type = slides.TextAutofitType.NONE
    frame.margin_left = frame.margin_right = 12
    frame.margin_top = frame.margin_bottom = 8
    paragraph = shape.text_frame.paragraphs[0]
    pp = paragraph.paragraph_format
    pp.right_to_left = slides.NullableBool.TRUE if rtl else slides.NullableBool.FALSE
    pp.alignment = slides.TextAlignment.RIGHT if rtl else slides.TextAlignment.LEFT
    pp.east_asian_line_break = slides.NullableBool.TRUE if cjk else slides.NullableBool.FALSE
    portion = paragraph.portions[0].portion_format
    portion.fill_format.fill_type = slides.FillType.SOLID
    portion.fill_format.solid_fill_color.color = "black"
    portion.latin_font = slides.FontData("Noto Sans")
    portion.complex_script_font = slides.FontData("Noto Naskh Arabic")
    portion.east_asian_font = slides.FontData("Noto Sans CJK SC")
    portion.font_height = 24
    return shape


def fits(shape):
    frame = shape.text_frame.text_frame_format
    rect = shape.text_frame.paragraphs[0].get_rect()
    width = shape.width - frame.margin_left - frame.margin_right
    height = shape.height - frame.margin_top - frame.margin_bottom
    return rect.width <= width + 1 and rect.height <= height + 1


def main():
    parser = argparse.ArgumentParser(description="Format Arabic, mixed-direction and Chinese PowerPoint text.")
    parser.parse_args()
    fonts = Path("fonts")
    for required in ("NotoSans-Regular.ttf", "NotoNaskhArabic-Regular.ttf", "NotoSansCJKsc-Regular.otf"):
        if not (fonts / required).is_file():
            parser.error(f"Missing required input: {fonts / required}")
    output = Path("output")
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        parser.error("Use a fresh directory or empty the output folder before running the example.")

    license_path = os.environ.get("ASPOSE_LICENSE_PATH")
    if license_path:
        slides.License().set_license(license_path)
    slides.FontsLoader.load_external_fonts([str(fonts.resolve())])
    try:
        with slides.Presentation() as deck:
            deck.slide_size.set_size(640, 360, slides.SlideSizeScaleType.DO_NOT_SCALE)
            page = deck.slides[0]
            arabic = text_box(page, "arabic", ARABIC, 85, 34, 470, 60, rtl=True)
            mixed = text_box(page, "mixed", MIXED, 85, 112, 470, 60, rtl=True)
            chinese = text_box(page, "chinese", CHINESE, 85, 195, 320, 22, cjk=True)
            initial_overflow = not fits(chinese)
            if initial_overflow:
                chinese.height = 125
            fit = all(fits(shape) for shape in (arabic, mixed, chinese))
            wrapped = chinese.text_frame.paragraphs[0].get_lines_count() > 1
            if not fit or not wrapped:
                parser.error("One or more text boxes did not fit or wrap. Check the fonts and box dimensions.")
            output.mkdir(exist_ok=True)
            pdf_options = slides.export.PdfOptions()
            pdf_options.default_regular_font = "Noto Sans"
            deck.save(str(output / "preview.pdf"), slides.export.SaveFormat.PDF, pdf_options)
            deck.save(str(output / "multilingual.pptx"), slides.export.SaveFormat.PPTX)

        with slides.Presentation(str(output / "multilingual.pptx")) as saved:
            shapes = {shape.name: shape.text_frame for shape in saved.slides[0].shapes if shape.name in {"arabic", "mixed", "chinese"}}
            rtl_enabled = all(shapes[name].paragraphs[0].paragraph_format.right_to_left == slides.NullableBool.TRUE
                              for name in ("arabic", "mixed"))
            result = {key + "_text": frame.text for key, frame in shapes.items()}
    finally:
        slides.FontsLoader.clear_cache()

    with pdfium.PdfDocument(output / "preview.pdf") as document, closing(document[0]) as page:
        with closing(page.render(scale=1)) as bitmap:
            bitmap.to_pil().save(output / "preview.png")

    report = {**result, "rtl_enabled": rtl_enabled, "initial_overflow_detected": initial_overflow,
              "cjk_wrapped": wrapped, "text_fits": fit,
              "evaluation_text_truncated": any("evaluation version limitation" in value for value in result.values())}
    (output / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
```

## Expected results

The example sets paragraph direction and alignment separately, assigns Latin, Arabic and Chinese fonts, and enables East Asian wrapping. It detects overflow in a short Chinese box, increases the height and verifies the actual paragraph bounds. Check `preview.pdf` or `preview.png` at 640 × 360 for `النتائج 2026 (ABC)`, the Chinese line breaks, and the absence of clipped text or missing glyphs. The saved PPTX retains editable text. The preview is rendered before the saved deck is reopened, so evaluation output can show a watermark while the reopened text is truncated.

The report is `output/report.json`. See the [Python developer guide](/slides/python-net/script-specific-font-mappings/) for related operations.
