---
title: "Extract Presentation Images"
type: docs
weight: 20
url: /python-net/examples/content-extraction/images/
description: "Save the original bytes used by embedded picture frames and track every use in the presentation."
---

Save the original bytes used by embedded picture frames and track every use in the presentation.

## Run the example

Download and extract [example.zip](example.zip). The archive includes the editable input presentation and the complete script.

Follow [Run the Python Examples](/slides/python-net/examples/getting-started/) for the Windows or Debian 12 commands and the native prerequisites. Use the supplied `requirements.txt` to install the pinned `aspose.slides==26.11.0` package. Run `example.py` with your virtual environment’s Python from the extracted project directory. Pass an optional PPTX argument to use another presentation. Set `ASPOSE_LICENSE_PATH` to an authorized license file for full text. Evaluation mode can truncate text in the report. Before each run, start in a fresh directory or empty `output`. The program refuses to reuse a nonempty output folder.

```python
import argparse
from hashlib import sha256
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
    parser = argparse.ArgumentParser(description="Extract original embedded picture bytes.")
    parser.add_argument("input", nargs="?", type=Path, default=Path("fixtures/extraction.pptx"))
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error(f"Input PPTX does not exist: {args.input}")
    output = Path("output")
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        parser.error("Use a fresh directory or empty the output folder before running the example.")

    license_path = os.environ.get("ASPOSE_LICENSE_PATH")
    if license_path:
        slides.License().set_license(license_path)

    (output / "images").mkdir(parents=True, exist_ok=True)
    extensions = {"image/png": "png", "image/jpeg": "jpg", "image/gif": "gif",
                  "image/bmp": "bmp", "image/tiff": "tif", "image/svg+xml": "svg"}
    images, links, missing = {}, [], []
    opening_text = ""
    with slides.Presentation(str(args.input)) as deck:
        for number, slide in enumerate(deck.slides, 1):
            for shape in walk(slide.shapes):
                if number == 1 and not opening_text and isinstance(shape, slides.AutoShape) and shape.text_frame is not None:
                    opening_text = shape.text_frame.text or ""
                if not isinstance(shape, slides.PictureFrame) or isinstance(shape, (slides.AudioFrame, slides.VideoFrame)):
                    continue
                picture = shape.picture_format.picture
                ref = {"slide": number, "shape": shape.name, "shape_id": shape.office_interop_shape_id}
                if picture.link_path_long:
                    links.append({**ref, "target": picture.link_path_long})
                    continue
                image = picture.image
                if image is None:
                    missing.append(ref)
                    continue
                data = bytes(image.binary_data)
                digest = sha256(data).hexdigest()
                if digest not in images:
                    extension = extensions.get(image.content_type, "bin")
                    path = f"images/{digest}.{extension}"
                    (output / path).write_bytes(data)
                    images[digest] = {"file": path, "sha256": digest, "content_type": image.content_type,
                                      "references": []}
                images[digest]["references"].append(ref)

    report = {"presentation": args.input.name, "opening_slide_text": opening_text,
              "evaluation_text_truncated": "evaluation version limitation" in opening_text,
              "images": list(images.values()), "links": links, "missing": missing}
    (output / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
```

## Expected results

The two references to the triangle share one saved PNG in `output/images/`. The report maps its SHA-256 and MIME type to slide positions, shape names and slide-scoped shape IDs. The linked-only picture appears under `links`; the script leaves its target untouched. A frame with a link is treated as linked even if it also contains a preview. This recipe covers picture frames, including grouped frames. It excludes audio/video icons, backgrounds and layout/master images. Cropping, effects and scaling require rendering.

The report is saved as `output/report.json`. Read more in the [Python developer guide](/slides/python-net/image/).
