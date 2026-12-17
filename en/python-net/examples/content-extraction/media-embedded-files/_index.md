---
title: "Extract Media and Embedded Files"
type: docs
weight: 30
url: /python-net/examples/content-extraction/media-embedded-files/
description: "Extract original audio, video and OLE file payloads and create a JSON manifest."
---

Extract original audio, video and OLE file payloads and create a JSON manifest.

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


def get_payload(shape):
    if isinstance(shape, slides.AudioFrame):
        target = shape.link_path_long
        audio = shape.embedded_audio if shape.embedded and not target else None
        names = {"audio/wav": "wav", "audio/x-wav": "wav", "audio/mpeg": "mp3"}
        return "audio", target, names.get(audio.content_type, "bin") if audio is not None else "bin", audio
    if isinstance(shape, slides.VideoFrame):
        target = shape.link_path_long
        video = shape.embedded_video if not target else None
        names = {"video/mp4": "mp4", "video/avi": "avi", "video/x-msvideo": "avi"}
        return "video", target, names.get(video.content_type, "bin") if video is not None else "bin", video
    if isinstance(shape, slides.OleObjectFrame):
        target = shape.link_path_long if shape.is_object_link else None
        data = None if shape.is_object_link else shape.embedded_data
        extension = data.embedded_file_extension.lstrip(".").lower() if data is not None else "bin"
        allowed = {"xlsx", "docx", "pptx", "pdf", "zip", "txt", "json", "html"}
        return "ole", target, extension if extension in allowed else "bin", data
    return None


def main():
    parser = argparse.ArgumentParser(description="Extract embedded audio, video and OLE payloads.")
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

    (output / "media").mkdir(parents=True, exist_ok=True)
    payloads, links, missing = [], [], []
    opening_text = ""
    with slides.Presentation(str(args.input)) as deck:
        for number, slide in enumerate(deck.slides, 1):
            for shape in walk(slide.shapes):
                if number == 1 and not opening_text and isinstance(shape, slides.AutoShape) and shape.text_frame is not None:
                    opening_text = shape.text_frame.text or ""
                media = get_payload(shape)
                if media is None:
                    continue
                kind, target, extension, payload = media
                identifier = shape.office_interop_shape_id
                ref = {"slide": number, "shape": shape.name, "shape_id": identifier, "kind": kind}
                if target:
                    links.append({**ref, "target": target})
                    continue
                if payload is None:
                    missing.append(ref)
                    continue
                data = bytes(payload.embedded_file_data if kind == "ole" else payload.binary_data)
                if not data:
                    missing.append(ref)
                    continue
                digest = sha256(data).hexdigest()
                path = f"media/{kind}-{number:03d}-{identifier}-{digest[:16]}.{extension}"
                (output / path).write_bytes(data)
                payloads.append({**ref, "file": path, "sha256": digest})

    report = {"presentation": args.input.name, "opening_slide_text": opening_text,
              "evaluation_text_truncated": "evaluation version limitation" in opening_text,
              "payloads": payloads, "links": links, "missing": missing}
    (output / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
```

## Expected results

The fixture yields a WAV, an MP4 and two embedded OLE payloads in `output/media/`. The manifest maps each file and SHA-256 to its slide and shape. Filenames use the payload kind, slide number, shape ID, hash and an allowed extension. Duplicate or unsafe shape names appear only as text in the manifest. The script lists the linked audio, video and OLE file targets separately. Treat extracted files as untrusted data and leave the files unopened unless you trust their source.

The report is saved as `output/report.json`. Read more in the [Python developer guide](/slides/python-net/manage-existing-ole-objects/).
