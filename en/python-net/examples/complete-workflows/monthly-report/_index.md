---
title: "Generate a Monthly Report"
type: docs
weight: 10
url: /python-net/examples/complete-workflows/monthly-report/
description: "Fill a branded sales report from a CSV file. Update an editable chart and table, repeat a detail slide for each row, and save PowerPoint and PDF copies."
---

Fill a branded sales report from a CSV file. Update an editable chart and table, repeat a detail slide for each row, and save PowerPoint and PDF copies.

## **Download and Run**

[Download the complete example](example.zip) and extract it into a writable folder. Keep `fixtures/` and `fonts/` beside `example.py`. Use Python 3.12 with the setup guide’s native dependencies. Run the commands for your operating system from the extracted folder. [Run the Python Examples](/slides/python-net/examples/getting-started/).

- **Windows** — Run `python -m venv .venv`, then `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.\.venv\Scripts\python.exe example.py`.
- **Linux** — Run `python3 -m venv .venv`, then `./.venv/bin/python -m pip install -r requirements.txt` and `./.venv/bin/python example.py`.

Set `ASPOSE_LICENSE_PATH` to your own valid license before running for unrestricted output. Evaluation may truncate text and add watermarks. Choose a new `--output` folder for each run.

## **Complete Program**

```python
from argparse import ArgumentParser
import hashlib
import json
import os
from pathlib import Path
import csv

import aspose.slides as slides
from aspose.slides import charts
from pypdf import PdfReader

base = Path(__file__).resolve().parent


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def configure(output):
    if output.exists():
        raise SystemExit('Choose a new output folder. Existing files are preserved.')
    fonts = base / 'fonts'
    if not (fonts / 'NotoSans-Regular.ttf').is_file():
        raise SystemExit('Extract the fonts folder beside example.py.')
    if license_path := os.environ.get('ASPOSE_LICENSE_PATH'):
        slides.License().set_license(license_path)
    slides.FontsLoader.load_external_fonts([str(fonts)])


def write_report(output, report):
    (output / 'result.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')


def named(slide, name):
    matches = [shape for shape in slide.shapes if shape.name == name]
    if len(matches) != 1:
        raise SystemExit(f'Expected one shape named {name}.')
    return matches[0]


def load_sales(path):
    with path.open(encoding='utf-8-sig', newline='') as csv_file:
        reader = csv.DictReader(csv_file)
        if reader.fieldnames != ['region', 'units', 'revenue_cents']:
            raise SystemExit('Expected region, units, and revenue_cents columns in that order.')
        sales = []
        for row in reader:
            try:
                region = (row['region'] or '').strip()
                units = int(row['units'])
                cents = int(row['revenue_cents'])
            except (ValueError, TypeError):
                raise SystemExit(f'Sales row {reader.line_num} needs integer units and cents.') from None
            if not region or units < 0 or cents < 0 or None in row:
                raise SystemExit(f'Sales row {reader.line_num} has an invalid region or amount.')
            sales.append((region, units, cents))
    if not sales:
        raise SystemExit('Sales input must contain at least one row.')
    return sales


def as_money(cents):
    whole, fraction = divmod(cents, 100)
    return f'${whole:,}.{fraction:02d}'


def fill_table(table, records):
    for _ in range(len(records) - 1):
        table.rows.add_clone(table.rows[1], False)
    for row, (region, units, cents) in zip(list(table.rows)[1:], records):
        for cell, value in zip(row, (region, str(units), as_money(cents))):
            cell.text_frame.text = value
            style = cell.text_frame.paragraphs[0].portions[0].portion_format
            style.latin_font = slides.FontData('Noto Sans')
            style.font_height = 13


def fill_chart(chart, records):
    data = chart.chart_data
    data.series.clear()
    data.categories.clear()
    data.categories.use_cells = True
    cells = data.chart_data_workbook
    cells.clear(0)
    series = data.series.add(cells.get_cell(0, 0, 1, 'Units'), charts.ChartType.CLUSTERED_BAR)
    for row, (region, units, _) in enumerate(records, start=1):
        data.categories.add(cells.get_cell(0, row, 0, region))
        series.data_points.add_data_point_for_bar_series(cells.get_cell(0, row, 1, units))


parser = ArgumentParser()
parser.add_argument('--sales', type=Path, default=base / 'fixtures' / 'sales.csv')
parser.add_argument('--month', default='April 2026')
parser.add_argument('--output', type=Path, default=Path('output'))
args = parser.parse_args()
configure(args.output)
records = load_sales(args.sales)
template = base / 'fixtures' / 'report-template.pptx'
original = {path: file_hash(path) for path in (template, args.sales)}
total_units = sum(units for _, units, _ in records)
total_cents = sum(cents for _, _, cents in records)

with slides.Presentation(str(template)) as deck:
    summary, detail = deck.slides[0], deck.slides[1]
    named(summary, 'Month').text_frame.text = args.month
    named(summary, 'Total').text_frame.text = f'{total_units} units | {as_money(total_cents)} in sales'
    fill_table(named(summary, 'Sales table'), records)
    fill_chart(named(summary, 'Editable units chart'), records)
    for region, units, cents in records:
        clone = deck.slides.add_clone(detail)
        named(clone, 'Region').text_frame.text = region
        named(clone, 'Units').text_frame.text = f'Units sold: {units}'
        named(clone, 'Revenue').text_frame.text = f'Sales revenue: {as_money(cents)}'
    deck.slides.remove_at(1)
    args.output.mkdir(parents=True)
    pptx, pdf = args.output / 'monthly-report.pptx', args.output / 'monthly-report.pdf'
    deck.save(str(pptx), slides.export.SaveFormat.PPTX)
    deck.save(str(pdf), slides.export.SaveFormat.PDF)

with slides.Presentation(str(pptx)) as reopened:
    summary = reopened.slides[0]
    data = named(summary, 'Editable units chart').chart_data
    title = named(summary, 'Heading').text_frame.text
    report = {'total_units': total_units, 'total_revenue_cents': total_cents,
              'chart_labels': [item.as_cell.value for item in data.categories],
              'editable_chart_units': [int(item.value.as_cell.value) for item in data.series[0].data_points],
              'table_rows': len(named(summary, 'Sales table').rows), 'slides': len(reopened.slides),
              'pdf_pages': len(PdfReader(pdf, strict=True).pages),
              'evaluation_truncated': 'evaluation version limitation' in title,
              'inputs_unchanged': all(file_hash(path) == before for path, before in original.items())}
write_report(args.output, report)
```

## **Check the Output**

The supplied data has 46 units and $1,355.50 in sales. The first slide summarizes the three regions, and each region has a detail slide. Open the chart’s data sheet to inspect the same unit values.

The CSV uses integer units and cents so totals stay exact. The program rejects an empty data file. To substitute the data, use `--sales` and `--month` and choose a new `--output` folder. Review wrapping and reserve extra summary space for longer lists or labels.

See also [Edit chart data](/slides/python-net/manage-chart-workbook-data/), [Clone slides](/slides/python-net/clone-slides/).
