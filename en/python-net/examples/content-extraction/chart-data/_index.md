---
title: "Extract Chart Data"
type: docs
weight: 50
url: /python-net/examples/content-extraction/chart-data/
description: "Read categories and numeric series from a clustered column chart and extract its embedded XLSX."
---

Read categories and numeric series from a clustered column chart and extract its embedded XLSX.

## Run the example

Download and extract [example.zip](example.zip). The archive includes the editable input presentation and the complete script.

Follow [Run the Python Examples](/slides/python-net/examples/getting-started/) for the Windows or Debian 12 commands and the native prerequisites. Use the supplied `requirements.txt` to install the pinned `aspose.slides==26.11.0` package. Run `example.py` with your virtual environment’s Python from the extracted project directory. Pass an optional PPTX argument to use another presentation. Set `ASPOSE_LICENSE_PATH` to an authorized license file for full text. Evaluation mode can truncate text in the report. Before each run, start in a fresh directory or empty `output`. The program refuses to reuse a nonempty output folder.

```python
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import posixpath
from urllib.parse import unquote
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import aspose.slides as slides


NS = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "c": "http://schemas.openxmlformats.org/drawingml/2006/chart",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
REL_ID = "{" + NS["r"] + "}id"


def internal_parts(archive, part):
    folder, name = posixpath.split(part)
    rels_name = posixpath.join(folder, "_rels", name + ".rels")
    if rels_name not in archive.namelist():
        return {}
    rels = ET.fromstring(archive.read(rels_name))
    targets = {}
    for relationship in rels:
        if relationship.get("TargetMode") == "External":
            continue
        target = unquote(relationship.attrib["Target"])
        path = target[1:] if target.startswith("/") else posixpath.normpath(posixpath.join(folder, target))
        targets[relationship.attrib["Id"]] = path
    return targets


def workbook_paths(archive):
    """Map standard PPTX chart shape IDs to workbook parts that actually exist."""
    presentation = "ppt/presentation.xml"
    parts = internal_parts(archive, presentation)
    root = ET.fromstring(archive.read(presentation))
    paths = {}
    for number, slide in enumerate(root.findall("p:sldIdLst/p:sldId", NS), 1):
        slide_part = parts[slide.attrib[REL_ID]]
        slide_parts = internal_parts(archive, slide_part)
        slide_xml = ET.fromstring(archive.read(slide_part))
        for shape in slide_xml.findall(".//p:graphicFrame", NS):
            chart = shape.find(".//c:chart", NS)
            if chart is None:
                continue
            identity = shape.find("p:nvGraphicFramePr/p:cNvPr", NS)
            chart_part = slide_parts[chart.attrib[REL_ID]]
            chart_xml = ET.fromstring(archive.read(chart_part))
            data = chart_xml.find("c:externalData", NS)
            if data is not None:
                target = internal_parts(archive, chart_part).get(data.attrib[REL_ID])
                if target and target in archive.namelist():
                    paths[(number, int(identity.attrib["id"]))] = target
    return paths


def walk(shapes):
    for shape in shapes:
        if isinstance(shape, slides.GroupShape):
            yield from walk(shape.shapes)
        else:
            yield shape


def chart_record(shape, number, output, archive, workbooks):
    identifier = shape.office_interop_shape_id
    data = shape.chart_data
    row = {"slide": number, "shape": shape.name, "shape_id": identifier,
           "type": shape.type.name, "categories": None, "series": None,
           "workbook": None, "workbook_sha256": None, "external_workbook": None,
           "workbook_status": "unavailable"}
    if data.data_source_type == slides.charts.ChartDataSourceType.EXTERNAL_WORKBOOK:
        row["workbook_status"] = "external"
        row["external_workbook"] = data.external_workbook_path or None
        return row
    if shape.type == slides.charts.ChartType.CLUSTERED_COLUMN and not data.use_secondary_categories:
        row["categories"] = [category.value for category in data.categories]
        row["series"] = [{"name": series.name.to_string(), "values": [point.value.data for point in series.data_points]}
                         for series in data.series]
    workbook_part = workbooks.get((number, identifier))
    if workbook_part and workbook_part.lower().endswith(".xlsx"):
        workbook = archive.read(workbook_part)
        path = f"chart-{number:03d}-{identifier}.xlsx"
        (output / path).write_bytes(workbook)
        row.update(workbook=path, workbook_sha256=sha256(workbook).hexdigest(), workbook_status="embedded")
    elif workbook_part:
        row["workbook_status"] = "unsupported_format"
    return row


def main():
    parser = argparse.ArgumentParser(description="Extract chart data without refreshing linked workbooks.")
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

    output.mkdir(exist_ok=True)
    charts = []
    opening_text = ""
    with ZipFile(args.input) as archive, slides.Presentation(str(args.input)) as deck:
        workbooks = workbook_paths(archive)
        for number, slide in enumerate(deck.slides, 1):
            for shape in walk(slide.shapes):
                if number == 1 and not opening_text and isinstance(shape, slides.AutoShape) and shape.text_frame is not None:
                    opening_text = shape.text_frame.text or ""
                if isinstance(shape, slides.charts.Chart):
                    charts.append(chart_record(shape, number, output, archive, workbooks))

    report = {"presentation": args.input.name, "opening_slide_text": opening_text,
              "evaluation_text_truncated": "evaluation version limitation" in opening_text, "charts": charts}
    (output / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
```

## Expected results

The internal chart reports the three categories and both numeric series, including zero, a negative value and decimals. For an external workbook, the script records its path and leaves categories, series and the local workbook unset. Accessing chart values can load the external workbook, so the script checks the data source first. This example reads clustered column data with a single category axis. It follows standard PPTX part relationships to copy original embedded XLSX bytes. Cached chart values can exist without a workbook part. The report distinguishes those charts from charts with a workbook.

The report is saved as `output/report.json`. Read more in the [Python developer guide](/slides/python-net/manage-chart-workbook-data/).
